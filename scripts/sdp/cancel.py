# Add-on to sdp.py: pair-cancellation selection (clauses sharing a variable pair with opposite pair weight). author avaava791
import sys, json, numpy as np
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sdp.py')).read().replace('\nmain()\n', '\n')
exec(src)
def run(n, e, seed, out):
    beta = n ** e; m = int(round(n * beta))
    rng = np.random.default_rng(1000 * n + int(round(e * 10)) + 100000 * seed)
    V, S = gen(n, m, rng)   # same F as sdp.py
    occ = {}
    for c in range(m):
        for a, b in PAIRS:
            u, v = sorted((int(V[c,a]), int(V[c,b])))
            w = 0.5 if S[c,a] != S[c,b] else -0.5
            occ.setdefault((u, v), []).append((c, w))
    pairs = []   # (c1,c2) with opposite weight on a shared pair
    for key, L in occ.items():
        for i in range(len(L)):
            for j in range(i+1, len(L)):
                if L[i][1] == -L[j][1]: pairs.append((L[i][0], L[j][0]))
    rec0 = []
    keep = np.zeros(m, bool)
    for c1, c2 in pairs: keep[c1] = keep[c2] = True
    stats(n, V[keep], S[keep], 'cancel_all', f'pairs={len(pairs)}', rec0, seed)
    # frustrated pairs: 2-clause SDP < 2 (residual 4-cycle frustrated)
    fr = []
    for c1, c2 in pairs:
        idx = np.array([c1, c2]); used = np.unique(V[idx].ravel()); mp = {x:i for i,x in enumerate(used)}
        Vc = np.vectorize(mp.get)(V[idx]); M = build(len(used), Vc, S[idx]).toarray()
        import cvxpy as cp
        X = cp.Variable(M.shape, PSD=True); p = cp.Problem(cp.Maximize(cp.trace(M @ X)), [cp.diag(X) == 1]); p.solve(solver='SCS', eps=1e-8)
        if p.value < 3.9: fr.append((c1, c2))   # balanced residual 4-cycle gives 4, frustrated 2*sqrt(2)
    keep = np.zeros(m, bool)
    for c1, c2 in fr: keep[c1] = keep[c2] = True
    stats(n, V[keep], S[keep], 'cancel_frustr', f'npairs={len(fr)}', rec0, seed)
    used = np.zeros(n, bool); keep = np.zeros(m, bool); k = 0
    for c1, c2 in fr:
        vs = np.unique(V[[c1, c2]].ravel())
        if not used[vs].any(): used[vs] = True; keep[c1] = keep[c2] = True; k += 1
    stats(n, V[keep], S[keep], 'cancel_frustr_disj', f'npairs={k}', rec0, seed)
    for r in rec0: r.update(n=n, beta=beta, beta_exp=e, seed=seed)
    out += rec0
out = []
for n in [300, 600, 1000, 1500]:
    for e in [0.3, 0.4]:
        for sd in [1, 2]:
            run(n, e, sd, out); json.dump(out, open('cancel.json', 'w'), indent=1)
