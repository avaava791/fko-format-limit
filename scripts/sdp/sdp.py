# SDP(M')/(m'/sqrt(Δ')) on sub-formulas of random 3-CNF chosen by heuristic procedures. author avaava791
# SDP(M') = max <M',X>, X psd, X_ii=1.  lower bound: Burer-Monteiro (feasible X = VV^T, rows unit)
# upper bound: dual certificate  sum(y) + n'*max(0, lambda_max(M'-diag y)),  y_i = <v_i,(MV)_i>
# star bound: X = (I + 2bM')^2 scaled to diag<=1 (the star test vectors of manuscript.md §4–§5, optimal b on a grid)
import sys, json, time, resource
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh

def gen(n, m, rng):
    a = rng.integers(0, n, size=(m, 3), dtype=np.int32)
    bad = (a[:,0]==a[:,1])|(a[:,0]==a[:,2])|(a[:,1]==a[:,2])
    while bad.any():
        a[bad] = rng.integers(0, n, size=(bad.sum(), 3), dtype=np.int32)
        bad = (a[:,0]==a[:,1])|(a[:,0]==a[:,2])|(a[:,1]==a[:,2])
    S = rng.integers(0, 2, size=(m, 3), dtype=np.int8) * 2 - 1
    return a, S

PAIRS = [(0,1),(0,2),(1,2)]
def build(n, V, S):
    rows, cols, vals = [], [], []
    for a, b in PAIRS:
        w = np.where(S[:,a] != S[:,b], 0.5, -0.5)
        rows += [V[:,a], V[:,b]]; cols += [V[:,b], V[:,a]]; vals += [w, w]
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    M.sum_duplicates(); M.eliminate_zeros()
    return M

def eig(M, which, n):
    if n <= 400:
        w, x = np.linalg.eigh(M.toarray())
        return (w[-1], x[:,-1]) if which == 'LA' else (w[0], x[:,0])
    v0 = np.random.default_rng(12345).standard_normal(n)
    w, x = eigsh(M, k=1, which=which, v0=v0, tol=1e-9, maxiter=50000)
    return float(w[0]), x[:,0]

def rownorm(G):
    nr = np.linalg.norm(G, axis=1, keepdims=True); nr[nr == 0] = 1
    return G / nr

def bm(M, n, seed, iters=4000, tol=1e-7):
    k = min(n, int(np.ceil(np.sqrt(2*n))) + 4)
    V = rownorm(np.random.default_rng(seed).standard_normal((n, k)))
    lmin, _ = eig(M, 'SA', n); s = max(0.0, -lmin) * 0.5 + 1e-3  # half shift (empirically monotone; checked below)
    f_old = -np.inf; it = 0
    for it in range(1, iters+1):
        G = M @ V
        f = float(np.sum(G * V))
        if f - f_old < tol * max(1.0, abs(f)) and it > 20: break
        if f < f_old: s = 2*s + 1e-3   # safeguard: full shift if ascent fails
        f_old = f
        V = rownorm(G + s * V)
    G = M @ V; f = float(np.sum(G * V))
    y = np.sum(G * V, axis=1)
    mu, _ = eig((M - sp.diags(y)).tocsr(), 'LA', n)
    ub = float(y.sum() + n * max(0.0, mu))
    return f, ub, k, it

def star(M):
    M2 = M @ M
    fro = float(M.multiply(M).sum()); tr3 = float(M2.multiply(M).sum())
    dmax = float(M2.diagonal().max())
    best = (-np.inf, None)
    for b in np.geomspace(1e-3, 3, 200) / np.sqrt(max(dmax, 1e-9)):
        val = (4*b*fro + 4*b*b*tr3) / (1 + 4*b*b*dmax)
        if val > best[0]: best = (val, b)
    return best[0], best[1] * np.sqrt(dmax)

def scs(M):
    import cvxpy as cp
    n = M.shape[0]; X = cp.Variable((n, n), PSD=True)
    pr = cp.Problem(cp.Maximize(cp.trace(M.toarray() @ X)), [cp.diag(X) == 1])
    pr.solve(solver='SCS', eps=1e-6, max_iters=20000)
    return float(pr.value), pr.status

def stats(n, V, S, tag, param, out, seed, extra=None):
    m1 = len(V); rec = dict(type=tag, param=param, m=m1)
    if m1 == 0:
        rec.update(nprime=0); out.append(rec); print(json.dumps(rec), flush=True); return None, None
    used = np.unique(V.ravel()); idx = np.full(n, -1); idx[used] = np.arange(len(used))
    Vc = idx[V]; n1 = len(used)
    deg = np.bincount(Vc.ravel(), minlength=n1); dmax = int(deg.max())
    M = build(n1, Vc, S)
    t0 = time.time()
    lam, _ = eig(M, 'LA', n1)
    lb, ub, k, its = bm(M, n1, seed)
    st, c = star(M)
    norm = m1 / np.sqrt(dmax)
    rec.update(nprime=n1, dmax=dmax, davg=float(deg.mean()), lam_n=lam*n1, sdp_lb=lb, sdp_ub=ub,
               gap_rel=(ub-lb)/lb, bm_rank=k, bm_iters=its, star=st, star_c=c,
               ratio=lb/norm, ratio_star=st/norm, ratio_davg=lb/(m1/np.sqrt(deg.mean())), t_sdp=time.time()-t0)
    if n1 <= 250:
        v, status = scs(M); rec.update(scs=v, scs_status=status)
    if extra: rec.update(extra)
    out.append(rec); print(json.dumps(rec), flush=True)
    return M, Vc

def contrib_eig(V, S, x):
    c = np.zeros(len(V))
    for a, b in PAIRS:
        w = np.where(S[:,a] != S[:,b], 0.5, -0.5)
        c += 2 * w * x[V[:,a]] * x[V[:,b]]
    return c

def contrib_sdp(n, V, S, seed):
    # per-clause contribution to <M',VV^T> at the BM optimum (on full index space)
    used = np.unique(V.ravel()); idx = np.full(n, -1); idx[used] = np.arange(len(used)); Vc = idx[V]
    M = build(len(used), Vc, S)
    k = min(len(used), int(np.ceil(np.sqrt(2*len(used)))) + 4)
    W = rownorm(np.random.default_rng(seed).standard_normal((len(used), k)))
    lmin, _ = eig(M, 'SA', len(used)); s = max(0.0, -lmin) * 0.5 + 1e-3
    for _ in range(1500): W = rownorm(M @ W + s * W)
    c = np.zeros(len(V))
    for a, b in PAIRS:
        w = np.where(S[:,a] != S[:,b], 0.5, -0.5)
        c += 2 * w * np.sum(W[Vc[:,a]] * W[Vc[:,b]], axis=1)
    return c

def balance(n, V, S, rng):
    m = len(V); keep = np.ones(m, bool)
    d = np.zeros(n, dtype=np.int64); np.add.at(d, V.ravel(), S.ravel().astype(np.int64))
    Vl = V.tolist(); Sl = S.tolist(); dl = d.tolist()
    for it in range(30):
        removed = 0
        for c in rng.permutation(m).tolist():
            if not keep[c]: continue
            g = sum(abs(dl[v]) - abs(dl[v] - s) for v, s in zip(Vl[c], Sl[c]))
            if g > 0:
                keep[c] = False; removed += 1
                for v, s in zip(Vl[c], Sl[c]): dl[v] -= s
        if removed == 0: break
    return keep, it + 1

def main():
    n = int(sys.argv[1]); e = float(sys.argv[2]); seed = int(sys.argv[3]); outf = sys.argv[4]
    t0 = time.time()
    beta = n ** e; m = int(round(n * beta))
    rng = np.random.default_rng(1000 * n + int(round(e * 10)) + 100000 * seed)
    V, S = gen(n, m, rng)
    out = []
    def fin():
        for r in out: r.update(n=n, beta=beta, beta_exp=e, seed=seed)
        json.dump(out, open(outf, 'w'), indent=1)
    stats(n, V, S, 'full', None, out, seed); fin()
    # (1) eigvec-contribution deletion
    _, x0 = eig(build(n, V, S), 'LA', n)
    for p in [0.3, 0.5]:
        keep = np.ones(m, bool); x = x0
        for r in range(1, 4):
            idx = np.flatnonzero(keep); need = int(round(m * p * r / 3)) - (m - len(idx))
            keep[idx[np.argsort(-contrib_eig(V[idx], S[idx], x))[:need]]] = False
            _, x = eig(build(n, V[keep], S[keep]), 'LA', n)
            if r == 3: stats(n, V[keep], S[keep], 'eig_delete', f'p={p}', out, seed)
        fin()
    # (1') SDP-contribution deletion (BM solution)
    for p in [0.3, 0.5]:
        keep = np.ones(m, bool)
        for r in range(1, 4):
            idx = np.flatnonzero(keep); need = int(round(m * p * r / 3)) - (m - len(idx))
            keep[idx[np.argsort(-contrib_sdp(n, V[idx], S[idx], seed))[:need]]] = False
        stats(n, V[keep], S[keep], 'sdp_delete', f'p={p}', out, seed); fin()
    # (2) top-degree restriction
    deg = np.bincount(V.ravel(), minlength=n); order = np.argsort(-deg, kind='stable')
    for q in [0.1, 0.3]:
        T = np.zeros(n, bool); T[order[:int(q * n)]] = True
        keep = T[V].all(axis=1)
        stats(n, V[keep], S[keep], 'top_degree', f'q={q}', out, seed); fin()
    # (4) star of the max-degree vertex; (5) clauses inside N[v]; (6) random sparse fractions
    v = int(order[0]); st_ = (V == v).any(axis=1)
    stats(n, V[st_], S[st_], 'star_v', 'maxdeg', out, seed)
    N = np.zeros(n, bool); N[np.unique(V[st_].ravel())] = True
    keep = N[V].all(axis=1)
    stats(n, V[keep], S[keep], 'ball_v', 'N[v]', out, seed)
    for r_ in [0.02, 0.1]:
        keep = np.random.default_rng(99 + seed).random(m) < r_
        stats(n, V[keep], S[keep], 'random_frac', f'r={r_}', out, seed)
    fin()
    # (3) sign balancing
    keep, its = balance(n, V, S, np.random.default_rng(7 + n + seed))
    stats(n, V[keep], S[keep], 'balance', 'greedy', out, seed, extra=dict(passes=its)); fin()
    print(f'# n={n} e={e} seed={seed} done {time.time()-t0:.1f}s maxrss={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f}MB', flush=True)

main()
