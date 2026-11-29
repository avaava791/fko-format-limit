# λ'/sqrt(Δ'/2) on sub-formulas of random 3-CNF chosen by heuristic procedures. author avaava791
import sys, json, time, resource
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh

def gen(n, m, rng):
    V = np.empty((m, 3), dtype=np.int32)
    for start in range(0, m, 200000):
        k = min(200000, m - start)
        # distinct 3 vars: sample by rejection
        a = rng.integers(0, n, size=(k, 3), dtype=np.int32)
        bad = (a[:,0]==a[:,1])|(a[:,0]==a[:,2])|(a[:,1]==a[:,2])
        while bad.any():
            a[bad] = rng.integers(0, n, size=(bad.sum(), 3), dtype=np.int32)
            bad = (a[:,0]==a[:,1])|(a[:,0]==a[:,2])|(a[:,1]==a[:,2])
        V[start:start+k] = a
    S = rng.integers(0, 2, size=(m, 3), dtype=np.int8) * 2 - 1  # +1 pos, -1 neg
    return V, S

PAIRS = [(0,1),(0,2),(1,2)]
def build(n, V, S):
    rows, cols, vals = [], [], []
    for a, b in PAIRS:
        w = np.where(S[:,a] != S[:,b], 0.5, -0.5)
        rows += [V[:,a], V[:,b]]; cols += [V[:,b], V[:,a]]; vals += [w, w]
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    M.sum_duplicates()
    return M

def lam(M, n):
    v0 = np.random.default_rng(12345).standard_normal(n)
    w, x = eigsh(M, k=1, which='LA', v0=v0, tol=1e-8, maxiter=20000)
    return float(w[0]), x[:,0]

def stats(n, V, S, tag, param, out, extra=None):
    m1 = len(V)
    rec = dict(type=tag, param=param, m=m1)
    if m1 == 0:
        rec.update(nprime=0); out.append(rec); print(json.dumps(rec), flush=True); return None
    deg = np.bincount(V.ravel(), minlength=n)
    used = deg > 0
    dmax = int(deg.max()); davg = float(deg[used].mean())
    M = build(n, V, S)
    l, x = lam(M, n)
    d = np.zeros(n); np.add.at(d, V.ravel(), S.ravel().astype(float))
    imb = float(np.abs(d).sum() / deg.sum())
    rec.update(nprime=int(used.sum()), dmax=dmax, davg=davg, lam=l,
               r_max=l/np.sqrt(dmax/2), r_avg=l/np.sqrt(davg/2), imbalance=imb)
    if extra: rec.update(extra)
    out.append(rec); print(json.dumps(rec), flush=True)
    return x

def contrib(V, S, x):
    c = np.zeros(len(V))
    for a, b in PAIRS:
        w = np.where(S[:,a] != S[:,b], 0.5, -0.5)
        c += 2 * w * x[V[:,a]] * x[V[:,b]]
    return c

def balance(n, V, S, rng):
    m = len(V); keep = np.ones(m, bool)
    d = np.zeros(n, dtype=np.int64); np.add.at(d, V.ravel(), S.ravel().astype(np.int64))
    Vl = V.tolist(); Sl = S.tolist(); dl = d.tolist()
    for it in range(30):
        removed = 0
        for c in rng.permutation(m).tolist():
            if not keep[c]: continue
            vs = Vl[c]; ss = Sl[c]; g = 0
            for v, s in zip(vs, ss):
                g += abs(dl[v]) - abs(dl[v] - s)
            if g > 0:
                keep[c] = False; removed += 1
                for v, s in zip(vs, ss): dl[v] -= s
        if removed == 0: break
    return keep, it + 1

def main():
    n = int(sys.argv[1]); outf = sys.argv[2]
    exps = [float(e) for e in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.3, 0.4]
    res = []
    for e in exps:
        t0 = time.time()
        beta = n ** e; m = int(round(n * beta))
        rng = np.random.default_rng(1000 * n + int(e * 10))
        V, S = gen(n, m, rng)
        out = []
        x0 = stats(n, V, S, 'full', None, out)
        # (1) iterative eigvec-contribution deletion, 3 rounds
        for p in [0.1, 0.3, 0.5]:
            keep = np.ones(m, bool); x = x0
            for r in range(1, 4):
                target = int(round(m * p * r / 3))
                idx = np.flatnonzero(keep)
                need = target - (m - len(idx))
                c = contrib(V[idx], S[idx], x)
                kill = idx[np.argsort(-c)[:need]]
                keep[kill] = False
                x = stats(n, V[keep], S[keep], 'eig_delete', f'p={p},round={r}', out)
        # (2) restrict to top-degree vertices
        deg = np.bincount(V.ravel(), minlength=n)
        order = np.argsort(-deg, kind='stable')
        for q in [0.1, 0.3]:
            T = np.zeros(n, bool); T[order[:int(q * n)]] = True
            keep = T[V].all(axis=1)
            stats(n, V[keep], S[keep], 'top_degree', f'q={q}', out)
        # (3) sign balancing
        keep, its = balance(n, V, S, np.random.default_rng(7 + n))
        stats(n, V[keep], S[keep], 'balance', 'greedy', out, extra=dict(passes=its))
        for r in out: r.update(n=n, beta=beta, beta_exp=e)
        res += out
        print(f'# n={n} e={e} done {time.time()-t0:.1f}s maxrss={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f}MB', flush=True)
        json.dump(res, open(outf, 'w'), indent=1)

main()
