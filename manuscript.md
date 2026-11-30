# A density limit for FKO-type certificates of unsatisfiability of random 3-CNF, with subformulas allowed

**Author:** avaava791

**Abstract.** Feige, Kim and Ofek (FKO) showed that a random 3-CNF formula with $n$ variables and $m \ge C n^{1.4}$ clauses has, with high probability, a polynomial-size certificate of unsatisfiability built from a family of contradicting even covers together with a bound on a quadratic form. Guruswami, Kothari and Manohar (GKM) use certificates of the same shape, with the quadratic part bounded by a semidefinite program, in the smoothed setting. We ask whether a certificate of this shape can exist at lower density, even if the certifier may first pass to an arbitrary subformula. For the two forms we consider (the quadratic part bounded by the largest eigenvalue, or by the unit-diagonal SDP value) the answer is no. There is a constant $c_0>0$ such that for $m=\beta n$ with $\beta\le c_0 n^{0.4}$, with probability $1-O(n^{-0.2})$, up to the failure probability of a first-moment bound on short even covers, which we state explicitly, no subformula admits such a certificate. The main tool is a family of "star" test vectors, one per variable, which give the lower bound $\mathrm{SDP}(M')\ge c_5\, m'/\sqrt{\Delta'}$ for every subformula with $m'$ clauses and maximum degree $\Delta'$. The argument also applies to the certificates used in the sketch of [GKM, Lemma 9.6]. We also consider two relaxation-based ways of strengthening the counting side of such certificates: integer reasoning, in any sound proof system, from the premise that every cover contains a violated clause, and an upper bound on Max-2-LIN on a signed graph that lifts the clause constraints. At polynomial size and with labels of bounded size, neither exceeds $O(\log n)\cdot m'/k$, where $k$ is the length of the shortest cover used. Combined with the SDP bound, this shows that, with the probability of Theorem B, certificates with such counting sides do not exist on any subformula for $\beta\le c_0'n^{0.4}(\log n)^{-0.4}$ (Section 7). The bound $t/r\le m/k$ for the count itself is due to [FKO]. This is a negative result for certificates of this form. It says nothing about other refutation methods, and a lower bound for the true maximum of the quadratic part, independent of how it is certified, remains open.

---

## 0. Claims and status

"Independent check" below means a check by a separate model instance that had not seen the construction of the argument. It is **not** refereeing by a human expert; no human expert has refereed this note. "Numerics" means computations on small random instances (Section 8). They are evidence, not proofs.

| # | Claim | Proof on paper | Independent check | Numerics | Assumptions | Not checked / caveats |
|---|---|---|---|---|---|---|
| 1 | Lemma 3.1: whp every even cover of $F$ has length $\ge L=\varepsilon n/\beta^2$ | yes (§3) | yes, twice (one check carried it out in full, a later one re-derived it) | the first-moment bound was evaluated numerically: the threshold is $\approx 0.10\, n/\beta^2$ | $\beta\le n^{1/2-\delta}$; failure probability $p_L=O(\beta^2\log n/n)+O(n^{-1})$ | a sharper rate for $p_L$ is not claimed |
| 2 | Lemma 3.2: whp properties (P2)–(P8) of $F$ (degrees, codegrees, $E_v$, density, common neighbours, the count $X$) | yes (§3.2) | yes, with corrections (Appendix) | no | $\beta\le c_0 n^{0.4}$ | (P8): the variance estimate is given in outline only |
| 3 | Lemma 4.2 (star test vector): $\lambda'\ge\sqrt{d/2}-1/4-E_v/(4d)$ | yes (§4) | yes | the identity was checked directly on 60 stars ($n=400,\ \beta=8$) | cleaned star (Lemma 4.1) | — |
| 4 | Theorem A (spectral form, subformulas allowed) | yes (§4.3), also a consequence of Theorem B | yes, with corrections | subformulas chosen by heuristic procedures, $n\le 20000$ (§8.1) | $\beta\le c_0n^{0.4}$; the formalization of Definition 2.2 | that Definition 2.2 matches every variant in [FKO] was not checked (the original FKO paper was not read by the checker) |
| 5 | Theorem B (SDP form, subformulas allowed), $\mathrm{SDP}(M')\ge c_5 m'/\sqrt{\Delta'}$ for all $F'$ with $m'\ge L$ | yes (§5) | yes, with corrections | SDP solved on subformulas chosen by heuristic procedures, $n\le1500$ (§8.2) | $\beta\le c_0n^{0.4}$; probability $1-O(n^{-0.2})-p_L$ | as in 2 for (P8) |
| 6 | Corollary C (certificates of [GKM, §9]) | yes (§6) | yes (the checker read [GKM, §3 Fact 3.6, §9]) | no | the reading of [GKM, §9] stated in §6 | the semirandom improvement in [GKM] that uses the 2-XOR refutation of [Wit17] is **not** covered |
| 7 | Remark 2.5 (no subformula: $I(F)=\Theta(n\sqrt\beta)$ already suffices) | outline (§2.4) | carried out within the first check, not re-checked | no | certificate for $F$ itself | — |
| 8 | Proposition 7.2 (hitting form): $W\le\tau\le\mathrm H_r\tau^*\le(1+\ln r)m'/k$ | yes (§7.2) | yes | no | odd covers of length $\ge k$, multiplicity $\le r$ | the bound $t/r\le m'/k$ for the count itself is in [FKO]; $\tau\le\mathrm H_r\tau^*$ is classical |
| 9 | Proposition 7.4 (signed-graph form): counting side $\le16q\ln(\lvert\mathcal V\rvert+1)m'/k$ | yes (§7.3) | yes | no | $k\ge6q$ | the Kikuchi example is read as the bipartite graph between levels $\ell$ and $\ell+1$ (Remark 7.5) |
| 10 | Corollary 7.6 (density, counting sides of forms (i)–(ii)) | yes (§7.4), using (2.3) | yes, with corrections (Appendix, items 26–29, 35) | no | $\beta\le c_0'n^{0.4}(\log n)^{-0.4}$; $q=O(1)$; $r,\lvert\mathcal V\rvert\le n^a$; probability $1-O(n^{-0.2})-p_L$ | for general $q$: $\beta^{2.5}\gtrsim n/(q\log n)$; as in 2 for (P8) |
| 11 | Proposition 7.7 (parity LP): value $\le m'/k$ | yes (§7.5) | yes ($k\ge3$ in the check of the claims; $k\ge2$ and both parities re-checked on the text) | no | covers of length $\ge k\ge2$ | [FWK05] not read |
| — | Novelty | — | — | — | — | searched only in the eight papers listed in §9.7 ([FKO], [MT], [GKM, §9], [RRS], [HKMMS], [FO07], [BKNPW], [SH]); not exhaustive. [FKO] contains a heuristic count for the whole formula (§1, Remark 2.5); we are not aware of a statement of this limit as a theorem For Section 7: the parts read are listed in §7.6. [GKM, §9] was not checked for statements of that kind, and [HKM, §4] and [FWK05] were not read, so the novelty of Section 7 is not established. |

For rows 8–11 there were two independent checks. The first was made on a statement of the claims and their proofs, written before Section 7 (Appendix, items 26–33). The second was made on the text of Section 7 itself (Appendix, items 34–40). The corrections from both are applied.

---

## 1. Introduction

Let $F$ be a random 3-CNF formula with $n$ variables and $m=\beta n$ clauses. For $\beta$ above the satisfiability threshold, $F$ is unsatisfiable with high probability, and one asks for short certificates of this fact. Feige, Kim and Ofek [FKO] gave polynomial-size certificates of unsatisfiability for $m\ge C n^{1.4}$, i.e. $\beta \ge C n^{0.4}$, below the density $n^{1.5}$ at which spectral refutation is known to be efficient [FO07]. Their certificate has two parts:

1. a family of $t$ *contradicting even covers* $E_1,\dots,E_t$, i.e. sets of clauses in which every variable occurs an even number of times and whose signs have the parity property of [FKO], so that every assignment violates a "defect" in each cover; each clause is used in at most $r$ of the covers;
2. a bound, by quantities that can be checked in polynomial time, on how many such defects any assignment can absorb. These are a linear "imbalance" term $I$ and a quadratic term bounded spectrally by $\lambda\, n$, where $\lambda$ is the largest eigenvalue of a matrix built from the formula.

The certificate is valid when $t > r(I+\lambda n)/2$ (in the normalization of §2). GKM [GKM, §9] use certificates of the same shape. There the linear part is bounded by $\|B\|_1$, the quadratic part by an SDP relaxation of the $\infty\to1$ norm, and the cubic part by disjoint even covers ("ideal FKO witnesses", [GKM, Def. 9.3]). In the smoothed setting the certifier also guesses a subformula $\psi'$.

**Why $n^{1.4}$.** The exponent can be read off from a simple accounting. All even covers of $F$ are long: whp none has fewer than $L=\varepsilon n/\beta^2$ clauses (Lemma 3.1). Since each clause is used at most $r$ times, $tL\le rm$. If the right-hand side is as large as for the whole formula, $I(F)=\Theta(n\sqrt\beta)$ and (for $\beta\gg\log n$) $\lambda(F)=\Theta(\sqrt\beta)$, the inequality $t>r(I+\lambda n)/2$ forces $\varepsilon n^2\sqrt\beta/\beta^2\lesssim \beta n$, i.e. $\beta^{2.5}\gtrsim n$, which is $\beta\gtrsim n^{0.4}$ (Remark 2.5). This accounting is already in [FKO] as a heuristic for the whole formula: [FKO, §1.1, p. 4] estimates that the method can "potentially work" for $\beta>n^{2/5}$, [FKO, §2, p. 5, after Definition 2.3] notes that necessarily $tk\le md$ (in its notation), and [FKO, §3.1] calls $\beta=n^{0.4}$ the smallest value of interest (page numbers refer to the version we read). Remark 2.5 writes this count out for $F$ itself (in outline; Theorem B with $F'=F$ gives it rigorously); what this note adds is the version for subformulas and for the SDP form.

**The question.** Unsatisfiability of $F$ follows from that of any subformula $F'\subseteq F$, and a certifier may present the certificate for a well-chosen $F'$. On a subformula the imbalance $I(F')$ can be made $0$ by keeping sign-balanced clauses, and the eigenvalue $\lambda(F')$ could in principle be much smaller than $\sqrt{m'/n'}$. The naive bound $\lambda(F')\gtrsim m'/(n'\Delta)$ from the trace only shows that no certificate exists for $\beta\lesssim n^{1/3}$. We ask:

> *Can a certificate of FKO form exist below density $n^{1.4}$, if the certifier may choose the subformula?*

**Result.** No, for both the spectral form and the SDP form (Theorems A and B), with probability $1-O(n^{-0.2})$ up to the explicit failure probability of Lemma 3.1. The key estimate is that **every** subformula $F'$ of $F$ that is long enough to contain an even cover satisfies $\mathrm{SDP}(M')\ge c_5\, m'/\sqrt{\Delta'}$ (hence $\lambda'n'\ge c_5m'/\sqrt{\Delta'}$). The lower bound is witnessed by one star vector per variable (Section 5). Since $\Delta'\le\Delta(F)=O(\beta+\log n)$ while the certificate needs $\mathrm{SDP}(M')<2m'/L$, we get $\sqrt{\Delta'}\gtrsim L$, which again forces $\beta^{2.5}\gtrsim n$.

This is a negative result for certificates of this form. It does not bound other refutation methods. It also leaves open whether the *true* maximum of the quadratic part (rather than its spectral or SDP bound) can be small on some subformula (Section 9).

**Organization.** Section 2 fixes the model, the matrices and the two certificate forms, and states the results. Section 3 proves that even covers are long and collects the other high-probability properties of $F$ we use. Section 4 introduces the star test vector and proves Theorem A. Section 5 proves Theorem B. Section 6 applies it to the certificates of [GKM, §9]. Section 7 bounds two relaxation-based forms of the counting side and combines them with the SDP bound. Section 8 reports numerics, and Section 9 discusses scope and open problems. The appendix lists the corrections made after the independent checks.

---

## 2. Setting and statement

### 2.1 Model

$F$ consists of $m=\beta n$ clauses $C_1,\dots,C_m$, drawn independently. Each clause is a uniformly random 3-element set of variables from $[n]$ (three distinct variables) together with independent uniform signs. Clauses are drawn with replacement, so two clauses may lie on the same 3-set. For a clause $C$ and a variable $u\in C$ write $s_C(u)\in\{\pm1\}$ for the sign of the literal of $u$ in $C$. We assume $1\le\beta\le c_0 n^{0.4}$ throughout. Asymptotic notation refers to $n\to\infty$. "Whp" means with probability $1-o(1)$; explicit rates are given where needed.

A *subformula* is any subset $F'\subseteq F$ of the clauses. We write $m'=|F'|$, $n'$ for the number of variables occurring in $F'$, $\deg'(v)$ for the number of clauses of $F'$ containing $v$, and $\Delta'=\max_v\deg'(v)$. The same quantities for $F$ are written without primes, e.g. $\Delta(F)$.

The *codegree* $\mathrm{codeg}_{F'}(u,w)$ of two variables is the number of clauses of $F'$ containing both. The *graph of $F$* is the graph on $[n]$ in which $u\sim w$ when $\mathrm{codeg}_F(u,w)\ge1$. $N_F(v)$ is the neighbourhood of $v$ in it.

**Notation for multiplicities.** To avoid a clash with degrees, the multiplicity bound of a certificate (how many covers a clause may belong to) is written $r$, and $d$, $d_v$ always denote degrees.

### 2.2 Matrices

For a clause $C$ let $M_C=\tfrac12\bigl(I_C-s_Cs_C^{\top}\bigr)$, supported on $C\times C$. Its diagonal is $0$, its off-diagonal entries are $(M_C)_{uw}=-\tfrac12 s_C(u)s_C(w)$, and its eigenvalues are $-1,\tfrac12,\tfrac12$. Put
$$M'=\sum_{C\in F'}M_C=-\tfrac12A',\qquad A'_{uw}=\sum_{C\in F',\ C\ni u,w}s_C(u)s_C(w)\ (u\ne w),\quad A'_{uu}=0,$$
as $n'\times n'$ matrices on the variables of $F'$. Let $\lambda'=\lambda_{\max}(M')=-\tfrac12\lambda_{\min}(A')$. Let $I'=\sum_v|\mathrm{pos}'_v-\mathrm{neg}'_v|\ge0$ be the imbalance of $F'$, where $\mathrm{pos}'_v,\mathrm{neg}'_v$ count positive and negative occurrences of $v$ in $F'$. The unit-diagonal SDP value is
$$\mathrm{SDP}(M')=\max\{\langle M',X\rangle:\ X\succeq0,\ X_{vv}=1\ \forall v\}.$$
Since $\operatorname{tr}X=n'$, we have $\mathrm{SDP}(M')\le\lambda'n'$.

### 2.3 Certificates of FKO form

For the original construction we refer to [FKO], and for the "ideal FKO witness" to [GKM, Def. 9.3]. The two forms analysed here are the following.

**Definition 2.1 (even cover).** An *even cover* is a nonempty set of clauses in which every variable occurs an even number of times. Its *length* is its number of clauses. A *contradicting* even cover is an even cover with the sign-parity property of [FKO]. Sections 3–6 use only the even-cover property; Section 7 uses the sign condition in the form stated in §7.1.

**Definition 2.2 (spectral FKO-form certificate for $F'$).** A family of contradicting even covers $E_1,\dots,E_t\subseteq F'$ and an integer $r\ge1$ such that each clause of $F'$ lies in at most $r$ of the $E_i$, and
$$t>\tfrac r2\bigl(I'+\lambda'n'\bigr).\tag{2.1}$$

**Definition 2.3 (SDP FKO-form certificate for $F'$).** The same, with $\lambda'n'$ replaced by $\mathrm{SDP}(M')$:
$$t>\tfrac r2\bigl(I'+\mathrm{SDP}(M')\bigr).\tag{2.2}$$
Because $\mathrm{SDP}(M')\le\lambda'n'$, condition (2.2) is weaker than (2.1), so a spectral certificate is also an SDP certificate. If the linear and quadratic parts are bounded jointly by one SDP with an extra coordinate $x_0$, the block-diagonal choice $X_{00}=1$, $X_{0v}=0$ is feasible, so the joint value is at least $\mathrm{SDP}(M')$ and the arguments below apply unchanged.

**Scope of the definitions.** These definitions follow the shape of the FKO witness: covers, multiplicity, linear plus quadratic bound. We have not checked that they match every variant in [FKO]. Constant factors in (2.1)–(2.2) only change the constants $c_0$ and $\varepsilon$ below. Replacing $n'$ by $n$ in (2.1) makes the condition stronger, so the same negative result holds for that variant.

### 2.4 Statement

**Theorem B (SDP form).** There are absolute constants $\varepsilon,c_0>0$ such that, for $1\le\beta\le c_0n^{0.4}$, with probability at least $1-O(n^{-0.2})-p_L(n)$ no subformula $F'\subseteq F$ has an SDP FKO-form certificate. Here $p_L(n)=O(\beta^2\log n/n)+O(n^{-1})$ is the failure probability of Lemma 3.1. In particular the probability is $1-O(n^{-0.2})$ for $\beta\le c_0n^{0.4}(\log n)^{-1/2}$, and $1-O(n^{-0.2}\log n)$ for all $\beta\le c_0n^{0.4}$.

The key estimate behind Theorem B is: with the same probability, every subformula $F'$ with $m'\ge L$ satisfies
$$\mathrm{SDP}(M')\ \ge\ c_5\,\frac{m'}{\sqrt{\Delta'}},\qquad c_5=\tfrac1{768}\approx\tfrac1{800}.\tag{2.3}$$

**Theorem A (spectral form).** Under the same hypotheses, whp no subformula $F'\subseteq F$ has a spectral FKO-form certificate. This follows from Theorem B with the same probability, because (2.1) implies (2.2). Section 4 gives a separate direct proof by a single star test vector and a density bound. That proof was checked independently on its own.

**Corollary C (certificates of [GKM, §9]).** Under the same hypotheses and with the same probability, no subformula admits a certificate of the form used in the sketch of [GKM, Lemma 9.6]. Such a certificate has the linear part bounded by $\|B\|_1$, the quadratic part bounded by the bipartite ($\infty\to1$) SDP for each pair of clause positions, and the cubic part bounded by disjoint even covers. See Section 6 for the precise reading and its limits.

The constants are only shown to exist. We do not optimize them. The value $c_5=1/768$ comes from the choice $c=1/96$ in §5. The numerics in §8 show that the best possible constant in (2.3) is at most $1.5$ (attained by a single clause) and at most $\sqrt2$ when two clauses lie on the same 3-set.

**Remark 2.4 (the parameter $L$).** $L=\varepsilon n/\beta^2\ge\varepsilon c_0^{-2}n^{0.2}$ for $\beta\le c_0n^{0.4}$. At $\beta\asymp n^{0.4}$ the three quantities $L^2\asymp n^{0.4}$, $\Delta(F)\asymp n^{0.4}$ and the threshold of the theorem meet, which is the source of the exponent $0.4$.

**Remark 2.5 (certificates for $F$ itself).** If the certificate must be for $F$ itself, no spectral input is needed. Each variable has $\mathrm{Poisson}(3\beta)$-like many occurrences with independent signs, so $\mathbb E|\mathrm{pos}_v-\mathrm{neg}_v|=\Theta(\sqrt\beta)$. Changing one clause changes $I(F)$ by at most $6$, so McDiarmid's inequality gives $I(F)=\Theta(n\sqrt\beta)$ whp. Then $\varepsilon(n/\beta^2)t\le r\beta n$ and $t>rI/2\ge rcn\sqrt\beta/2$ give $\beta^{2.5}>(c\varepsilon/2)n$. Here $r$ cancels and no logarithmic factors appear. The heuristic form of this count is due to [FKO, §1.1] (see §1); the remark only writes it out. On a subformula, $I(F')$ can be $0$, and the content of this note is the lower bound on the quadratic part that replaces it.

---

## 3. Length of even covers, and other properties of $F$

### 3.1 The first-moment bound

**Lemma 3.1.** Let $\beta\le n^{1/2-\delta}$ for a fixed $\delta>0$. There is an absolute $\varepsilon>0$ such that, with probability $1-p_L$ where $p_L=O(\beta^2\log n/n)+O(n^{-1})$, $F$ has no even cover of length less than $L=\varepsilon n/\beta^2$. Consequently, for every subformula $F'$, every even cover contained in $F'$ (in particular every contradicting one) has length at least $L$.

*Proof.* Fix $\ell$ distinct clause indices. The $\ell$ clauses have $3\ell$ variable slots. If they form an even cover, every variable occurs an even number of times among the slots, so $3\ell$ is even and the slots can be partitioned into $3\ell/2$ pairs of slots carrying the same variable. There are at most $(3\ell-1)!!$ such pairings. Fix one pairing. Reveal the slots one at a time in a fixed order. For each pair, the slot revealed later must equal the one revealed earlier. Conditioned on everything revealed so far, a slot of a uniform 3-set is uniform over at least $n-2$ variables (those not already used in its own clause), so this happens with probability at most $1/(n-2)$. Pairs inside one clause are impossible, since the three variables of a clause are distinct. Hence the pairing is realized with probability at most $(n-2)^{-3\ell/2}$, and
$$\mathbb E\bigl[\#\{\text{even covers of length }\ell\}\bigr]\ \le\ \binom m\ell(3\ell-1)!!\,(n-2)^{-3\ell/2}\ \le\ \Bigl(\frac{e\beta n}{\ell}\Bigr)^{\ell}(3\ell)^{3\ell/2}(n-2)^{-3\ell/2}\ \le\ \bigl(c\,\beta\sqrt{\ell/n}\bigr)^{\ell}$$
for an absolute constant $c$ and $n$ large. Sum over $\ell<L$:

- $2\le\ell\le\log n$: each term is at most $q^\ell$ with $q=c\beta\sqrt{\log n/n}=o(1)$ (since $\beta\le n^{1/2-\delta}$), so the sum is $O(q^2)=O(\beta^2\log n/n)$.
- $\log n<\ell<\varepsilon n/\beta^2$: here $c\beta\sqrt{\ell/n}\le c\sqrt\varepsilon$, so the sum is at most $\sum_{\ell>\log n}(c\sqrt\varepsilon)^\ell$. Choosing $\varepsilon$ with $c\sqrt\varepsilon\le e^{-1}$, this is $O(n^{-1})$.

By Markov's inequality, with probability $1-p_L$ there is no even cover of length $<L$, not merely few of them. An even cover contained in $F'$ is an even cover of $F$. $\square$

A numerical evaluation of the first-moment bound (the smallest $\ell$ at which the bound exceeds $1$, for $n=10^6,10^8$ and $\beta=n^{0.2},n^{0.3}$) places the threshold at about $0.10\,n/\beta^2$ in all four cases.

**Consequence for certificates.** Since every $E_i$ has length $\ge L$ and each clause lies in at most $r$ of them,
$$tL\ \le\ \sum_i|E_i|\ =\ \sum_{C\in F'}\#\{i:C\in E_i\}\ \le\ r\,m'.\tag{3.1}$$
This holds for covers of mixed lengths and for any $r$. Combined with (2.1) and $I'\ge0$, it gives $\lambda'n'<2t/r\le 2m'/L$; combined with (2.2), $\mathrm{SDP}(M')<2m'/L$. Moreover $t\ge1$, since the right-hand side of (2.1)/(2.2) is $\ge0$. So $F'$ contains an even cover and
$$m'\ \ge\ L.\tag{3.2}$$

### 3.2 Other high-probability properties of $F$

Call a neighbour $u$ of $v$ *bad* (for $F'$) if $\mathrm{codeg}_{F'}(v,u)\ge2$. Codegrees in $F'$ are at most those in $F$, so all statements below about $F$ transfer to every $F'$ simultaneously. Let $\beta\le c_0n^{0.4}$, so that $\beta^2/n\le c_0^2n^{-0.2}$.

**Lemma 3.2.** With the stated failure probabilities, $F$ has the following properties.

- **(P2) Maximum degree.** $\Delta(F)\le C(\beta+\log n)$. The degree is $\mathrm{Bin}(m,3/n)$ with mean $3\beta$; Chernoff and a union bound over $n$ variables give failure $O(n^{-1})$. The $\log n$ term is needed when $\beta<\log n$.
- **(P3) Codegrees.** No pair of variables lies in $4$ or more clauses: the expected number of such pairs is at most $n^2(C\beta/n)^4=O(c_0^4n^{-0.4})$. Every variable has at most $5$ neighbours of codegree $\ge2$: $\Pr[v\text{ has }\ge k\text{ such neighbours}]\lesssim(C\beta^2/n)^k$, and $k=6$ with a union bound over $v$ gives $n\cdot O(n^{-1.2})=O(n^{-0.2})$.
- **(P4) A codegree-one pair in every clause.** Every clause of $F$ contains a pair of codegree $1$ in $F$. A clause all of whose pairs have codegree $\ge2$ needs either other clauses covering its pairs (expected number $O(\beta^4/n^2)$) or a second clause on the same 3-set, which is the only way one other clause covers two of its pairs (expected number $O(\beta^2/n)$). Failure probability $O(\beta^2/n)=O(n^{-0.2})$.
- **(P5) Few clauses inside a neighbourhood.** For every $v$, the number of clauses of $F$ not containing $v$ that have at least two variables in $N_F(v)$ is $O(\beta^3/n+\log n)$. Condition on the clauses containing $v$. Then $k:=|N_F(v)|\le2\Delta(F)$, and the remaining clauses are independent uniform 3-sets not containing $v$. Each has two or more variables in $N_F(v)$ with probability $\le3k^2/n^2$, so the count is dominated by $\mathrm{Bin}(m,3k^2/n^2)$ with mean $O(\beta^3/n)$ (using (P2)). Chernoff and a union bound over $v$ give the claim with failure $O(n^{-1})$.
- **(P6) Density.** For every set $S$ of variables, the number $e(S)$ of clauses with all three variables in $S$ is at most $K\max(\beta,1)|S|$. Indeed $\Pr[e(S)\ge Ks]\le\binom{m}{Ks}(s/n)^{3Ks}\le\bigl(e\beta s^2/(Kn^2)\bigr)^{Ks}$ for $|S|=s$, and $\sum_s\binom ns(e\beta s^2/(Kn^2))^{Ks}=o(1)$ for a suitable $K=K'\max(\beta,1)$. Applied to the variable set of $F'$, this gives $m'/n'\le K\max(\beta,1)$. (Used only in §4.)
- **(P7) Common neighbours of clause pairs.** For a clause $D\in F$ and a pair $\{u,w\}\subset D$, let $\mathrm{cn}_D(u,w)$ be the number of variables $v\notin D$ adjacent in the graph of $F$ to both $u$ and $w$. The third variable $z$ of $D$ is always a common neighbour, so it is excluded. Then $\mathrm{cn}_D(u,w)\le8$ for all $D,u,w$. The expected value of $\mathrm{cn}_D(u,w)$ is about $(6\beta/n)^2n=36\beta^2/n\le36c_0^2n^{-0.2}$. For $\Pr[\mathrm{cn}_D(u,w)\ge k]$, take a first moment over configurations: $a$ clauses at $u$ and $a'$ at $w$ with $j=a+a'\le2k$ and at most $2j-k$ new variables give at most $\sum_jn^{2j-k}(\beta/n^2)^j\le C_k(\beta^2/n)^k$. Configurations through clauses containing both $u$ and $w$ contribute less. A union bound over the $O(\beta n)$ pairs $(D,\{u,w\})$ with $k=8$ gives failure $O\bigl(C_8\,\beta n(\beta^2/n)^8\bigr)=O(\beta^{17}/n^7)=O(c_0^{17}n^{-0.2})$. This is the rate-limiting step.
- **(P8) Clauses with two bad pairs.** Let $X$ be the number of clauses of $F$ at least two of whose three pairs have codegree $\ge2$ in $F$. Then $\mathbb EX=\Theta(\beta^3/n)+O(\beta^2/n)$, where the second term comes from two clauses on the same 3-set. Moreover $X\le2\,\mathbb EX+O(\log n)=O(c_0^3n^{0.2})+O(\log n)$ with failure probability $O(n^{-0.2})$. This uses the second moment: the configurations consist of three clauses, overlapping configurations contribute lower order, and $\operatorname{Var}X=O(\mathbb EX)+o(1)$. *This variance estimate is given in outline.* Markov's inequality is not enough here. What §5 needs is $X\le L/2$, and $\mathbb EX/L\asymp\beta^5/(\varepsilon n^2)\le Kc_0^5/\varepsilon$ is only a constant. So the concentration bound is used, and $c_0$ is chosen small with respect to $\varepsilon$ ($Kc_0^5/\varepsilon<1/8$), which together with $\log n\ll L$ gives $X\le L/2$.

Properties (P2)–(P8) are properties of $F$ alone, so they hold simultaneously for all subformulas $F'$, however they are chosen.

---

## 4. Star test vectors and the spectral form

### 4.1 Cleaning

Fix a subformula $F'$ and a variable $v$. The *star* of $v$ is the set of clauses of $F'$ containing $v$. To make the other two variables of the star's clauses distinct, we *clean* the star: **remove from the star every clause containing $v$ and a bad neighbour $u$** (i.e. $\mathrm{codeg}_{F'}(v,u)\ge2$). Let $d_v$ be the number of remaining clauses (the *cleaned degree*), and $N^*(v)$ the set of the $2d_v$ other variables of the remaining clauses.

**Lemma 4.1 (cleaning).** After cleaning, the $2d_v$ variables of $N^*(v)$ are distinct, each has codegree exactly $1$ with $v$ in $F'$, and no removed clause has a variable in $N^*(v)$. Under (P3), $d_v\ge\deg'(v)-15$.

*Proof.* If $u$ occurred in two remaining clauses, $u$ would be bad and both would have been removed. Suppose a removed clause $\{v,u,w\}$ with $u$ bad had $w\in N^*(v)$. Then $w$ lies in a remaining clause and in the removed one, so $\mathrm{codeg}_{F'}(v,w)\ge2$, $w$ is bad, and the remaining clause would also have been removed, a contradiction. By (P3) there are at most $5$ bad neighbours, each in at most $3$ clauses with $v$, so at most $15$ clauses are removed. $\square$

Removing *all* clauses at a bad neighbour, not just one of them, matters. If one kept one of the two clauses through $u$, the removed clause would still contribute to $A'_{vu}$ and leave an uncancelled $\pm b$ term in the computation below.

### 4.2 The star vector

For $v$ with cleaned degree $d=d_v\ge1$ and a parameter $b>0$, define $y=y^{(v)}\in\mathbb R^{n'}$ by
$$y_v=1,\qquad y_u=-b\,s_C(v)s_C(u)\quad\text{for }u\in N^*(v),\ u\in C\ \text{(the unique remaining clause through }v,u),$$
and $y=0$ elsewhere. Let
$$E_v=\sum_{\{u,w\}\subset N^*(v)}\Bigl|\sum_{D\in F',\ D\ni u,w,\ D\not\ni v}s_D(u)s_D(w)\Bigr|,$$
the total absolute weight that clauses *not containing $v$* put on pairs inside the support of $y$.

**Lemma 4.2 (star test vector).** $y^{\top}A'y\le-4bd+2b^2d+2b^2E_v$, equivalently
$$y^{\top}M'y\ \ge\ 2bd-b^2d-b^2E_v,\qquad \|y\|^2=1+2db^2.$$
With $b=1/\sqrt{2d}$ (so $\|y\|^2=2$),
$$\lambda'\ \ge\ \sqrt{d/2}-\tfrac14-\frac{E_v}{4d}.$$

*Proof.* Expand $y^\top A'y=\sum_{a\ne c}A'_{ac}y_ay_c$ over ordered pairs in the support.

- *Pairs $(v,u)$, $u\in N^*(v)$.* By Lemma 4.1 only the remaining clause $C$ contributes to $A'_{vu}$, so $A'_{vu}=s_C(v)s_C(u)$ and $A'_{vu}y_vy_u=-b\,s_C(v)^2s_C(u)^2=-b$. There are $2d$ such $u$ and two orders, giving $-4bd$.
- *Pairs $(u,w)$ inside one remaining clause $C=\{v,u,w\}$.* The contribution of $C$ is $s_C(u)s_C(w)\cdot b^2s_C(v)^2s_C(u)s_C(w)=+b^2$. This uses only $s^2=1$, so the sign is $+$ for every choice of signs. Two orders and $d$ clauses give $+2b^2d$.
- *All other contributions to pairs inside $N^*(v)$.* These come from clauses not containing $v$; by Lemma 4.1 no removed clause through $v$ has two variables in the support. Their total is at most $2b^2E_v$ in absolute value.

Then $M'=-A'/2$ gives the second form. For the eigenvalue, $\lambda_{\min}(A')\le y^\top A'y/\|y\|^2\le(-4bd+2b^2d+2b^2E_v)/2=-\sqrt{2d}+\tfrac12+E_v/(2d)$, and $\lambda'=-\lambda_{\min}(A')/2$. $\square$

Lemma 4.2 was checked directly on $60$ stars of a random instance ($n=400$, $\beta=8$). The difference $y^\top A'y-(-4bd+2b^2d)$ equals the contribution of clauses not containing $v$, and is at most $2b^2E_v$.

**Bounding $E_v$.** Since $F'\subseteq F$ and $N^*(v)\subseteq N_F(v)$, each pair in $E_v$ is covered by clauses of $F$ not containing $v$ with two variables in $N_F(v)$, and each such clause covers at most $3$ pairs. Hence
$$E_v(F')\ \le\ 3\,\#\{D\in F:\ v\notin D,\ |D\cap N_F(v)|\ge2\}\ =\ O(\beta^3/n+\log n)\quad\text{by (P5)},\tag{4.1}$$
uniformly in $v$ and in the (arbitrary) choice of $F'$.

### 4.3 Proof of Theorem A

Assume (P1) (Lemma 3.1) and (P2)–(P6), and suppose $F'$ has a spectral FKO-form certificate. By (3.1), (2.1) and $I'\ge0$,
$$\lambda'n'\ <\ 2m'/L.\tag{4.2}$$
By (P6), $m'/n'\le K\beta$.

*Case $m'/n'\le L/4$.* By (P4) some clause $C\in F'$ has a pair $\{u,w\}$ of codegree $1$ in $F$, hence in $F'$, so $A'_{uw}=s_C(u)s_C(w)$. With $y=e_u-s_C(u)s_C(w)e_w$ we get $y^\top A'y=-2$, $\|y\|^2=2$, so $\lambda_{\min}(A')\le-1$ and $\lambda'\ge1/2$. Then $\lambda'n'\ge n'/2\ge2m'/L$, contradicting (4.2).

*Case $m'/n'>L/4$.* Then $\Delta'\ge3m'/n'>3L/4=3\varepsilon n/(4\beta^2)\ge(3\varepsilon/4c_0^2)\,n^{0.2}$. Apply Lemma 4.2 at a vertex $v$ of maximum degree in $F'$, with $d=d_v\ge\Delta'-15$ (Lemma 4.1). By (4.1),
$$\frac{E_v}{d}=O\Bigl(\frac{\beta^3/n+\log n}{\varepsilon n/\beta^2}\Bigr)=O\Bigl(\frac{\beta^5}{\varepsilon n^2}\Bigr)+o(1)=O(c_0^5/\varepsilon)+o(1).$$
Making $c_0$ smaller only improves this, so there is no circularity in the constants. Hence $\lambda'\ge\sqrt{\Delta'/2}-O(1)\ge c_1\sqrt{m'/n'}$. Inserting this into (4.2) gives $c_1\sqrt{m'n'}<2m'/L$, i.e. $\sqrt{m'/n'}>c_1L/2=c_1\varepsilon n/(2\beta^2)$. With $m'/n'\le K\beta$ we get $\beta^{2.5}>c_2n$, which fails for $\beta\le c_0n^{0.4}$ once $c_0^{2.5}<c_2$. $\square$

For $\beta<\log n$ the second case is empty. Whether $\beta$ is below the satisfiability threshold plays no role. The proof uses Lemma 4.2 only in the regime $\Delta'\gtrsim n^{0.2}$. In the regime $\Delta'=O(1)$ the absolute constant in $\lambda'\ge\sqrt{\Delta'/2}$ can fail: a matching of disjoint clauses has $\lambda'=1/2$ and $\Delta'=1$, ratio $1/\sqrt2$ (see §8.1). The statement is therefore up to constants.

---

## 5. The SDP form

Throughout this section fix $F'$ with $m'\ge L$ (which (3.2) guarantees for any certificate), and set
$$b=c/\sqrt{\Delta'},\qquad 0<c\le1/96.$$
Clean every star as in §4.1, and put
$$X=\sum_{v}y^{(v)}y^{(v)\top},$$
the sum over all variables $v$ of $F'$ of the star vectors of §4.2 with this common $b$. A vertex with $d_v=0$ contributes $e_ve_v^\top$.

### 5.1 Value, diagonal, and feasibility

Since $X$ is a sum of outer products, $\langle M',X\rangle=\sum_vy^{(v)\top}M'y^{(v)}$. There are no cross terms between different stars. By Lemma 4.2 and $b\le1$ (so $2b-b^2\ge b$),
$$\langle M',X\rangle\ \ge\ b\sum_vd_v\ -\ b^2\sum_vE_v.\tag{5.1}$$

*Diagonal.* $X_{uu}=\sum_v(y^{(v)}_u)^2$. The star of $u$ contributes $1$. A variable $u$ is a neighbour in the star of $v$ only through a clause containing $u$ and $v$, and each clause containing $u$ makes $u$ a neighbour in at most $2$ stars, each with weight $b^2$. Hence $X_{uu}\le1+2\deg'(u)b^2\le1+2c^2$.

*Feasibility.* $X\succeq0$, so $\tilde X=X/(1+2c^2)+D$, with $D$ the nonnegative diagonal matrix making $\tilde X_{uu}=1$, is feasible for $\mathrm{SDP}(M')$. Since $M'$ has zero diagonal, $\langle M',D\rangle=0$. Therefore
$$\mathrm{SDP}(M')\ \ge\ \frac{\langle M',X\rangle}{1+2c^2}.\tag{5.2}$$
If the certificate's SDP also has a coordinate $x_0$ for the linear part, extend $\tilde X$ block-diagonally with $\tilde X_{00}=1$, $\tilde X_{0v}=0$. This is still feasible and gives the same value.

### 5.2 The cross terms: $\sum_vE_v\le24m'$

**Lemma 5.1.** Under (P7), $\sum_vE_v\le24\,m'$ for every $F'$.

*Proof.* Each $|\sum_D s_D(u)s_D(w)|$ in $E_v$ is at most the number of clauses $D\in F'$ with $D\ni u,w$ and $D\not\ni v$. Exchanging the order of summation,
$$\sum_vE_v\ \le\ \sum_{D\in F'}\ \sum_{\{u,w\}\subset D}\#\{v\notin D:\ u,w\in N^*(v)\}\ \le\ \sum_{D\in F'}\sum_{\{u,w\}\subset D}\mathrm{cn}_D(u,w),$$
because $N^*(v)\subseteq N_F(v)$. Here $\mathrm{cn}_D$ counts common neighbours other than the third variable of $D$, as in (P7). The condition $v\notin D$ excludes that variable automatically. By (P7) each term is at most $8$, and there are $3$ pairs per clause. $\square$

(A coefficient $2$ in front of $\mathrm{cn}$ is not needed. It would give $48m'$ and change only constants.)

### 5.3 Incidences retained by cleaning: $\sum_vd_v\ge m'/2$

A clause $D=\{x,y,z\}\in F'$ is removed from the star of $x$ only if $xy$ or $xz$ has codegree $\ge2$ in $F'$. It is removed from **all three** stars only if the bad pairs form a vertex cover of the triangle $xyz$, which happens if and only if at least two of its three pairs are bad. Codegrees in $F'$ are at most those in $F$, so such a clause is one of the $X$ clauses of (P8). Every other clause of $F'$ is retained in at least one star, so
$$\sum_vd_v\ \ge\ m'-X\ \ge\ m'-L/2\ \ge\ m'/2,$$
using (P8) (in the form $X\le L/2$, which needs $c_0$ small relative to $\varepsilon$) and $m'\ge L$ from (3.2). Two clauses on the same 3-set have all three pairs bad, so they fall under this count; their expected number $O(\beta^2/n)$ is the second term of $\mathbb EX$.

(When $m'/n'$ is large one can instead use $\sum_vd_v\ge3m'-O(n')$, since each vertex loses $O(1)$ incidences by Lemma 4.1. The bound $m'-X$ covers all subformulas at once and needs no case distinction.)

### 5.4 Proof of Theorem B

Assume (P1)–(P3), (P7), (P8). For every $F'$ with $m'\ge L$, by (5.1), (5.2), Lemma 5.1, §5.3 and $\Delta'\ge1$,
$$\mathrm{SDP}(M')\ \ge\ \frac{1}{1+2c^2}\Bigl[\frac{c}{\sqrt{\Delta'}}\cdot\frac{m'}2-\frac{c^2}{\Delta'}\cdot24m'\Bigr]\ \ge\ \frac{c\,m'}{8\sqrt{\Delta'}}\qquad(c\le1/96).$$
Indeed $24c^2/\Delta'\le24c^2/\sqrt{\Delta'}\le c/(4\sqrt{\Delta'})$, so the bracket is at least $cm'/(4\sqrt{\Delta'})$, and $1+2c^2\le2$. With $c=1/96$ this is (2.3) with $c_5=1/768\approx1/800$.

Now suppose $F'$ has an SDP FKO-form certificate. Then $m'\ge L$ by (3.2), and by (3.1), (2.2) and $I'\ge0$, $\mathrm{SDP}(M')<2m'/L$. Combining with (2.3),
$$\sqrt{\Delta'}\ >\ c_5L/2,\qquad\text{i.e.}\qquad\Delta'\ >\ \frac{c_5^2\varepsilon^2n^2}{4\beta^4}.$$
By (P2), $\Delta'\le\Delta(F)\le C(\beta+\log n)$. If $\beta\ge\log n$ this gives $\beta^5\gtrsim n^2$, i.e. $\beta^{2.5}\gtrsim n$, which contradicts $\beta\le c_0n^{0.4}$ for $c_0$ small with respect to $\varepsilon$, $C$ and $c_5$. If $\beta<\log n$ it gives $\log n\gtrsim n^2/\log^4n$, which is false. No logarithmic factor enters the conclusion. Neither the density bound (P6) nor a case distinction between dense and sparse subformulas is needed.

*Probability.* The failure probabilities are $p_L$ from Lemma 3.1, $O(n^{-1})$ from (P2), $O(n^{-0.2})$ from (P3), $O(c_0^{17}n^{-0.2})$ from (P7), and $O(n^{-0.2})$ from (P8). The total is $O(n^{-0.2})+p_L$, as stated. (P7), and to the same order the second-moment step (P8), limit the rate. $\square$

**Remark 5.2 (Theorem A from Theorem B).** Since $\mathrm{SDP}(M')\le\lambda'n'$, (2.3) also gives $\lambda'n'\ge c_5m'/\sqrt{\Delta'}$ for every $F'$ with $m'\ge L$. So Theorem A holds with the probability of Theorem B. The direct proof of §4 uses the density bound (P6) instead of (P7)–(P8).

---

## 6. Application to the SDP certificates of [GKM, §9]

We read the certificate in the sketch of [GKM, Lemma 9.6] as follows.

- The *cubic part* is bounded by disjoint even covers, an "ideal FKO witness" [GKM, Def. 9.3]. This is the case $r=1$ of Definition 2.3.
- The *linear part* is bounded by $\|B\|_1\ge0$, which plays the role of $I'\ge0$. Only nonnegativity is used.
- The *quadratic part*: for each of the three pairs of positions $k=(i,j)$ in a clause, form the homogeneous quadratic form $\frac1{|H|}\sum_C\xi\xi\,x_{C_i}x_{C_j}$ with matrix $A^{(k)}$. Bound it by an SDP relaxation of the $\infty\to1$ norm (a bilinear-form SDP within a factor less than $2$ of the maximum). [GKM, §9] does not write out the SDP. The form in [GKM, §3, Fact 3.6] is $\max\operatorname{tr}(AZ)$ over $Z\succeq0$, $Z_{ii}=1$, which is the unit-diagonal form.
- In the smoothed setting, the certifier guesses a subformula $\psi'$, which corresponds to our $F'$.

**Bipartite form dominates the unit-diagonal form.** Let $\mathrm{SDP}_{\rm bip}(A)=\max\sum_{u,w}A_{uw}\langle p_u,q_w\rangle$ over unit vectors. Taking $p=q$ makes every unit-diagonal $Z$ feasible, and $q\mapsto-q$ flips the sign. So
$$\mathrm{SDP}_{\rm bip}(A)\ \ge\ \max\bigl(\mathrm{SDP}(A),\mathrm{SDP}(-A)\bigr).$$
Symmetrizing $A$ does not change $\langle A,Z\rangle$. Bounding the three position-pair terms separately can only increase the total: $\sum_k\mathrm{SDP}(A^{(k)})\ge\mathrm{SDP}(\sum_kA^{(k)})$, since a common $Z$ is feasible for each term. Up to the normalizations $1/8$ and $1/|H|$, which put the same constant on both sides of the certificate inequality, $\sum_kA^{(k)}$ is $\pm M'$. Hence the quadratic bound of such a certificate is at least a constant times $\mathrm{SDP}(M')$, and the inequality goes in the direction the negative result needs.

**Corollary C.** Under the hypotheses of Theorem B and with the same probability, no subformula $F'\subseteq F$ admits a certificate of the form just described, for any fixed constant in front of the linear-plus-quadratic bound. The constant affects only $c_0$.

*Proof.* As in §5.4. (3.1) with $r=1$ and the certificate inequality give $\mathrm{SDP}(M')\lesssim m'/L$, which contradicts (2.3) and (P2) for $\beta\le c_0n^{0.4}$. $\square$

**Limits of this application.** (1) The name "GKM form" here refers only to the certificate in the sketch of [GKM, Lemma 9.6]: $\|B\|_1$, the Grothendieck-type SDP, and ideal FKO witnesses. (2) For 3-SAT in the semirandom setting, [GKM] also uses the 2-XOR refutation of [Wit17] (see [GKM] for the reference). That refutation may not be of SDP form. We have not checked it, and it is **outside the scope** of this note. (3) [GKM, §9] is an existence result. It does not state that $n^{1.4}$ is a limit of this form, and we do not attribute such a statement to it.

---

## 7. A ceiling for two relaxation-based forms of the counting side

The certificates of §2.3 compare two numbers. After division by $r$, the left-hand side of (2.1)–(2.2) is $t/r$, a *counting side*: every assignment violates, in the 3-XOR sense, at least $t/r$ clauses of $F'$. The right-hand side bounds the same number from above for satisfying assignments, and Sections 4–5 show that this upper bound is large on every subformula with $m'\ge L$. This section asks whether the counting side can be made larger than $t/r$ by other reasoning about the same even covers. We answer this for two precisely defined forms:

- integer reasoning, in any sound proof system, from the premise that every cover of a family contains a violated clause (Proposition 7.2);
- an upper bound on a Max-2-LIN instance on a signed graph whose edges are labelled by clauses and which lifts the clause constraints (Proposition 7.4).

At polynomial size and with labels of bounded size, a counting side of either form is at most $O(\log n)\cdot m'/k$. Here $k$ is the length of the shortest cover used; for Proposition 7.4 it is the length of the shortest odd even cover contained in $F'$. For the count $t/r$ itself, $t/r\le m'/k$ is already in [FKO] (§7.6). Combined with (2.3), this gives Corollary 7.6. Proposition 7.7 gives the same ceiling, without the logarithm, for a linear-programming relaxation with parity constraints. The statements concern these forms only. They do not bound every counting side obtained from a relaxation (§7.6).

### 7.1 Violated clauses and the counting side

For $x\in\{\pm1\}^n$ the literal of $u$ in $C$ is true when $s_C(u)x_u=+1$. Put
$$\varphi_C(x)=\prod_{u\in C}s_C(u)\,x_u,\qquad e_C(x)=\tfrac12\bigl(1-\varphi_C(x)\bigr),\qquad \nu_{F'}(x)=\sum_{C\in F'}e_C(x).$$
Thus $e_C(x)=1$ exactly when $C$ has $0$ or $2$ true literals ("$C$ is XOR-violated"), and $\nu_{F'}(x)$ is the number of XOR-violated clauses of $F'$.

*The reading of (2.1)–(2.2) used here.* If $x$ satisfies $F'$, then $\prod_{u\in C}(1-s_C(u)x_u)=0$ for every $C\in F'$. Expanding this product gives $e_C(x)=\tfrac12\sum_{u\in C}s_C(u)x_u+\tfrac12x^\top M_Cx$. Summing over $C$ (with $x$ restricted to the variables of $F'$),
$$\nu_{F'}(x)\ \le\ \tfrac12\bigl(I'+x^\top M'x\bigr)\ \le\ \tfrac12\bigl(I'+\mathrm{SDP}(M')\bigr)\ \le\ \tfrac12\bigl(I'+\lambda'n'\bigr),$$
since $xx^\top$ is feasible for $\mathrm{SDP}(M')$.

*Odd covers.* Let $E$ be an even cover. Each $x_u$ occurs an even number of times in $\prod_{C\in E}\varphi_C(x)$, so this product equals $\sigma(E):=\prod_{C\in E}\prod_{u\in C}s_C(u)$ for every $x$. Call $E$ *odd* if $\sigma(E)=-1$. Then $\sum_{C\in E}e_C(x)$ is odd for every $x$, and in particular at least $1$. If $\sigma(E)=+1$, it is even for every $x$. In both cases $\sum_{C\in E}e_C(x)\equiv\pi(E)\pmod 2$, where $\pi(E)=1$ if $E$ is odd and $\pi(E)=0$ otherwise. In this section, a "contradicting" even cover (Definition 2.1) means an odd one. Sections 3–6 use only the even-cover property, and we have not re-checked that this matches the wording of [FKO]. For odd covers $E_1,\dots,E_t\subseteq F'$ with multiplicity at most $r$,
$$r\,\nu_{F'}(x)\ \ge\ \sum_{i=1}^t\sum_{C\in E_i}e_C(x)\ \ge\ t,$$
so $\nu_{F'}(x)\ge t/r$. Together with the previous paragraph, (2.1) or (2.2) shows that $F'$ is unsatisfiable.

**Definition 7.1 (counting side; generalized certificates).** A *counting side* for $F'$ is a number $W$, given with a proof that $\nu_{F'}(x)\ge W$ for every $x\in\{\pm1\}^n$. A *generalized SDP certificate* for $F'$ is a counting side $W$ with
$$W\ >\ \tfrac12\bigl(I'+\mathrm{SDP}(M')\bigr).\tag{7.1}$$
A *generalized spectral certificate* is the same with $\lambda'n'$ in place of $\mathrm{SDP}(M')$. Definitions 2.3 and 2.2 are the case $W=t/r$. As in §2.3, constant factors in (7.1) change only the constants below.

### 7.2 The hitting form

Let $\mathcal E=\{E_1,\dots,E_t\}$, $t\ge1$, be odd even covers contained in $F'$. Assume each has length at least $k$ and each clause of $F'$ lies in at most $r$ of them. The *hitting premises* are
$$e\in\{0,1\}^{F'},\qquad\sum_{C\in E_i}e_C\ \ge\ 1\quad(i=1,\dots,t).\tag{7.2}$$
By §7.1, the vector $e(x)=(e_C(x))_C$ satisfies (7.2) for every $x$. Let $\tau$ be the minimum of $\sum_Ce_C$ subject to (7.2), and let $\tau^*$ be the value of its linear-programming relaxation ($e\in[0,1]^{F'}$). A counting side $W$ is of *hitting form* if $\sum_Ce_C\ge W$ holds for every $e$ satisfying (7.2). This includes every $W$ derived from (7.2) in a proof system that is sound on $0/1$ points, for instance a cutting-plane derivation of any rank and any size. The count $t/r$ is of hitting form: sum the premises and use the multiplicity bound.

**Proposition 7.2 (hitting form).** Every counting side $W$ of hitting form satisfies
$$W\ \le\ \tau\ \le\ \mathrm H_r\,\tau^*\ \le\ (1+\ln r)\,\frac{m'}{k},\qquad\text{and}\qquad \frac tr\ \le\ \tau^*,\tag{7.3}$$
where $\mathrm H_r=\sum_{j=1}^r1/j$ is the harmonic number.

*Proof.* A minimizer for $\tau$ satisfies (7.2), so $\sum_Ce_C\ge W$ holds there, and $W\le\tau$. For the second inequality, take the covers $E_1,\dots,E_t$ as the ground set and let each clause $C$ define the set $\{i:C\in E_i\}$, of size at most $r$. A $0/1$ vector satisfies (7.2) exactly when the clauses with $e_C=1$ cover the ground set. So $\tau$ is the minimum size of a set cover and $\tau^*$ is its LP value, and the greedy bound for set cover [Lov75], [Chv79] gives $\tau\le\mathrm H_r\tau^*$. The point $e\equiv1/k$ is feasible for the LP since $|E_i|\ge k$, so $\tau^*\le m'/k$. Finally, $\mathrm H_r\le1+\ln r$. For the last statement, $y_i\equiv1/r$ is feasible for the dual packing LP ($\sum_{i:C\in E_i}y_i\le1$ for all $C$), so $t/r\le\tau^*$. $\square$

The inequality $t/r\le m'/k$ is (3.1), and it is in [FKO] (§7.6). Proposition 7.2 adds that integer reasoning from (7.2), in any sound proof system and at any size, gains at most a factor $1+\ln r$ over this bound. The premises (7.2) do not keep the information that $\sum_{C\in E_i}e_C$ is *odd*, nor the relation $e=e(x)$. Reasoning that uses either is not covered (§7.6).

### 7.3 The signed-graph form

**Definition 7.3 (labelled signed graph with a lift).** Let $G=(\mathcal V,\mathcal A)$ be a finite multigraph with a nonempty edge set. Loops and parallel edges are allowed. Each edge $a$ has endpoints $S_a,T_a$ (possibly equal), a weight $w_a>0$, a sign $\sigma_a\in\{\pm1\}$ and a *label* $\Lambda_a$, which is a nonempty multiset of clauses of $F'$ with $|\Lambda_a|\le q$. A *lift* assigns to every $x\in\{\pm1\}^n$ a vector $z=z(x)\in\{\pm1\}^{\mathcal V}$ such that
$$\sigma_a\,z_{S_a}z_{T_a}\ =\ \prod_{C\in\Lambda_a}\varphi_C(x)\qquad\text{for all }a\in\mathcal A.\tag{7.4}$$
Put $W_G=\sum_aw_a$, $\kappa_C=\sum_{a:\,C\in\Lambda_a}w_a$ and $\kappa=\max_C\kappa_C$, and let $R$ be any number with
$$R\ \ge\ \max_{z\in\{\pm1\}^{\mathcal V}}\ \sum_{a\in\mathcal A}w_a\sigma_a\,z_{S_a}z_{T_a}.\tag{7.5}$$
Examples are $|\mathcal V|$ times the largest eigenvalue of the symmetrized signed weighted adjacency matrix, the unit-diagonal SDP value, a degree-2 sum-of-squares bound in $z$, and the maximum itself. The counting side of *signed-graph form* is $W=(W_G-R)/(2\kappa)$.

This is a counting side. Fix $x$ and let $z=z(x)$. Then
$$\sum_aw_a\sigma_az_{S_a}z_{T_a}=W_G-2\sum_aw_a\,[\sigma_az_{S_a}z_{T_a}=-1]\ \le\ R,$$
so the edges with $\sigma_az_{S_a}z_{T_a}=-1$ have total weight at least $(W_G-R)/2$. By (7.4), each such edge has a clause $C\in\Lambda_a$ with $e_C(x)=1$. Hence $(W_G-R)/2\le\sum_{C:\,e_C(x)=1}\kappa_C\le\kappa\,\nu_{F'}(x)$.

A *cycle* of $G$ is a closed walk without repeated vertices. A loop is a cycle of length $1$, and two parallel edges form a cycle of length $2$. A cycle is *frustrated* if the product of the signs $\sigma_a$ along it is $-1$. Let $g(G)$ be the length of a shortest frustrated cycle ($\infty$ if there is none). Let
$$\Phi(G)=\min_{z\in\{\pm1\}^{\mathcal V}}\sum_aw_a\,[\sigma_az_{S_a}z_{T_a}=-1]$$
be the weighted frustration index. Let $k$ be the minimum length of an odd even cover contained in $F'$ ($\infty$ if there is none).

**Proposition 7.4 (signed-graph form).** In the setting of Definition 7.3, assume $k\ge6q$. Then
$$\frac{W_G-R}{2\kappa}\ \le\ \frac{\Phi(G)}{\kappa}\ \le\ 16\,q\,\ln(|\mathcal V|+1)\,\frac{m'}{k}.\tag{7.6}$$
If $k=\infty$, the right-hand side is read as $0$, and $\Phi(G)=0$.

*Proof.* **Step 1.** $\max_z\sum_aw_a\sigma_az_{S_a}z_{T_a}=W_G-2\Phi(G)$, so (7.5) gives $(W_G-R)/2\le\Phi(G)$.

**Step 2 (a frustrated cycle gives an odd even cover).** Let $a_1,\dots,a_\ell$ be a frustrated cycle, and multiply (7.4) along it. Each vertex of the cycle occurs in two factors (for a loop, $z_{S}$ occurs twice), so $z$ cancels. For every $x$,
$$-1=\prod_{j=1}^{\ell}\sigma_{a_j}=\prod_{j=1}^{\ell}\prod_{C\in\Lambda_{a_j}}\varphi_C(x)=\prod_{C\in U}\varphi_C(x),$$
where $U\subseteq F'$ is the set of clauses that occur an odd number of times in the multiset union of the labels $\Lambda_{a_j}$ (we used $\varphi_C^2=1$). The right-hand side equals $\sigma(U)\prod_ux_u^{c_u}$, where $c_u$ is the number of clauses of $U$ containing $u$. It does not depend on $x$, so every $c_u$ is even (otherwise flipping $x_u$ would change the sign). Since the product is $-1$, $U$ is nonempty, so $U$ is an even cover, and $\sigma(U)=-1$, so $U$ is odd. Hence $k\le|U|\le q\ell$. This shows $g(G)\ge k/q\ge6$. In particular, if $k=\infty$ then $G$ has no frustrated cycle.

**Step 3 (region growing).** Write $g=g(G)$. If $g=\infty$, choose $z$ along a spanning forest so that the forest edges satisfy $\sigma_az_{S_a}z_{T_a}=+1$. Every other edge closes an unfrustrated cycle with the forest, so it is satisfied too, and $\Phi(G)=0$. Now let $6\le g<\infty$. Put $R_0=\lfloor(g-2)/2\rfloor$, so $R_0\ge(g-3)/2\ge g/4$, and put $\eta=2\ln(|\mathcal V|+1)/R_0$. We show
$$\Phi(G)\ \le\ 2\eta W_G\ =\ \frac{4\ln(|\mathcal V|+1)}{R_0}\,W_G\ \le\ \frac{16\ln(|\mathcal V|+1)}{g}\,W_G.\tag{7.7}$$
If $\eta>1$, the right-hand side exceeds $2W_G\ge\Phi(G)$, so assume $\eta\le1$.

(a) *Small balls are balanced.* Let $H$ be an induced subgraph of $G$, let $v$ be a vertex of $H$, and let $B_r$ be the set of vertices at distance at most $r$ from $v$ in $H$ (edge lengths $1$), with $r\le R_0$. Take a breadth-first tree of $H[B_r]$ rooted at $v$. Its depth is at most $r$. Each non-tree edge of $H[B_r]$, together with tree paths, closes a cycle of length at most $2r+1\le g-1$. That cycle is a cycle of $G$, so it is not frustrated. Choose $z$ on $B_r$ so that every tree edge satisfies $\sigma_az_{S_a}z_{T_a}=+1$. The product of $\sigma_az_{S_a}z_{T_a}$ around the cycle of a non-tree edge equals the product of the $\sigma_a$, which is $+1$, so every non-tree edge is satisfied as well. Thus all edges of $H[B_r]$ are satisfied simultaneously.

(b) *A ball with a small boundary.* Let $E_H(B)$ be the edges of $H$ with both ends in $B$ (loops included), and $\partial_HB$ the edges of $H$ with exactly one end in $B$. Put $\mathrm{vol}(B)=w(E_H(B))+W_G/|\mathcal V|$. The far ends of $\partial_HB_r$ lie in $B_{r+1}$, so $\mathrm{vol}(B_{r+1})\ge\mathrm{vol}(B_r)+w(\partial_HB_r)$. Suppose $w(\partial_HB_r)>\eta\,\mathrm{vol}(B_r)$ for all $r=0,\dots,R_0-1$. Then, since $\ln(1+\eta)\ge\eta/2$ for $0<\eta\le1$,
$$\mathrm{vol}(B_{R_0})\ >\ (1+\eta)^{R_0}\,\frac{W_G}{|\mathcal V|}\ \ge\ e^{\eta R_0/2}\,\frac{W_G}{|\mathcal V|}\ =\ (|\mathcal V|+1)\frac{W_G}{|\mathcal V|}.$$
This contradicts $\mathrm{vol}(B_{R_0})\le W_G+W_G/|\mathcal V|$. So there is $r_v\in\{0,\dots,R_0-1\}$ with $w(\partial_HB_{r_v})\le\eta\,\mathrm{vol}(B_{r_v})$.

(c) *Cutting.* Start with $H=G$. While $H$ is nonempty, pick a vertex $v$ of $H$, take $B=B_{r_v}$ as in (b), record $B$, and delete $B$ from $H$, which removes $E_H(B)$ and $\partial_HB$. The recorded balls partition $\mathcal V$, and there are at most $|\mathcal V|$ of them. Their edge sets $E_H(B)$ are disjoint, so the sum of their volumes is at most $W_G+W_G=2W_G$, and the deleted boundaries have total weight at most $2\eta W_G$. Every edge of $G$ lies either in some $E_H(B)$ or in some deleted boundary. By (a), choose $z$ on each ball so that all of its edges are satisfied. Then only boundary edges can be unsatisfied, which proves (7.7).

**Step 4.** Each label is nonempty, so each edge contributes its weight to at least one $\kappa_C$, and $W_G\le\sum_C\kappa_C\le m'\kappa$. Steps 1–3 give
$$\frac{W_G-R}{2\kappa}\ \le\ \frac{\Phi(G)}{\kappa}\ \le\ 16\ln(|\mathcal V|+1)\,\frac{m'}{g}\ \le\ 16\,q\ln(|\mathcal V|+1)\,\frac{m'}{k}.\qquad\square$$

**Remark 7.5 (on Definition 7.3).**

1. *Kikuchi graphs.* For clauses of three variables, a single Kikuchi level does not fit Definition 7.3 with one clause per label. If $|S|=|T|$ then $|S\triangle T|$ is even, so it cannot be the three variables of a clause. We therefore read "the Kikuchi graph at level $\ell$" with single-clause labels as the **bipartite graph between levels $\ell$ and $\ell+1$**. Its vertex set is $\mathcal V=\binom{[n]}{\ell}\cup\binom{[n]}{\ell+1}$, with $z_S(x)=\prod_{i\in S}x_i$. There is an edge $\{S,T\}$ with $|S|=\ell$, $|T|=\ell+1$ and $S\triangle T=\mathrm{vars}(C)$ for a clause $C\in F'$, with label $\{C\}$ and sign $\prod_{u\in C}s_C(u)$. Then $z_Sz_T=\prod_{u\in C}x_u$, and (7.4) holds with $q=1$. For two clauses $C_1,C_2\in F'$ sharing exactly one variable, a single level suffices: $S\triangle T=\mathrm{vars}(C_1)\triangle\mathrm{vars}(C_2)$ (four variables), the label is $\{C_1,C_2\}$, the sign is the product of the six signs, and $q=2$. Every subgraph of these graphs, with any positive weights, also has a lift. In these examples $\ln(|\mathcal V|+1)=O(\ell\log n)$. Proposition 7.4 is stated and proved for an arbitrary $G$ with a lift; the examples are illustrations only.
2. *Which relaxation is used does not matter.* (7.6) bounds $\Phi(G)$, which depends only on $G$. Every $R$ satisfying (7.5), including the exact maximum, gives a counting side at most the right-hand side of (7.6).
3. *When (7.6) says something.* The bound (7.6) is below the trivial bound $\nu_{F'}\le m'$ only when $16q\ln(|\mathcal V|+1)<k$. For the full Kikuchi graphs at level $\ell$, this requires $\ell\log n\lesssim k/q$. For random $F$, $k\ge L=\varepsilon n/\beta^2$ (Lemma 3.1). For larger $\ell$, that is, for super-polynomially large graphs, (7.6) gives nothing. We do not compare this in detail with the known Kikuchi-type refutations [RRS], [GKM].

### 7.4 Consequence for the density

**Corollary 7.6.** Fix constants $a\ge1$ and $q\ge1$. There are constants $c_0'>0$ and $n_0$, depending on $a$, $q$ and the constants of Theorem B, such that the following holds for $n\ge n_0$ and $1\le\beta\le c_0'\,n^{0.4}(\log n)^{-0.4}$. With probability at least $1-O(n^{-0.2})-p_L(n)$, where $p_L(n)=O(\beta^2\log n/n)+O(n^{-1})$ is the failure probability of Lemma 3.1 (the probability of Theorem B), no subformula $F'\subseteq F$ has a generalized SDP certificate (7.1), or a generalized spectral certificate, whose counting side is

- (i) of hitting form (§7.2) for a family with multiplicity $r\le n^a$, or
- (ii) of signed-graph form (Definition 7.3) for a graph with $|\mathcal V|\le n^a$ and labels of size at most $q$.

*Proof.* Work on the event of Theorem B, on which Lemma 3.1, (P2) and (2.3) hold, and take $c_0'\le c_0$. Here $\log$ is the natural logarithm. Suppose $F'$ has a certificate as stated, with counting side $W$. Since $M'$ has zero diagonal, $\mathrm{SDP}(M')\ge\langle M',I\rangle=0$. Also $I'\ge0$ and $\lambda'n'\ge\mathrm{SDP}(M')$. So in both forms (7.1) gives
$$W\ >\ \tfrac12\,\mathrm{SDP}(M')\ \ge\ 0.\tag{7.8}$$

*The assumption of Proposition 7.4 holds.* On the event of Lemma 3.1, every even cover of $F$ has length at least $L$. So for every $F'$, the number $k$ of Proposition 7.4 satisfies $k\ge L$ ($k=\infty$ is allowed). Moreover $L=\varepsilon n/\beta^2\ge\varepsilon c_0'^{-2}n^{0.2}(\log n)^{0.8}\ge6q$ for $n\ge n_0$. Hence $k\ge6q$, and Proposition 7.4 applies to every $F'$.

*$F'$ contains an odd even cover, so $m'\ge L$.* In case (i), the family consists of $t\ge1$ odd even covers contained in $F'$, each of length at least $L$. In case (ii), (7.8) and (7.6) give $\Phi(G)>0$. Then $G$ has a frustrated cycle (Step 3 of the proof of Proposition 7.4), and Step 2 turns it into an odd even cover $U\subseteq F'$. In both cases Lemma 3.1 gives $m'\ge L$, and the $k$ used in (7.3) or (7.6) is at least $L$.

*Upper bound on $W$.* In case (i), (7.3) gives $W\le(1+\ln r)m'/L\le(1+a\log n)\,m'/L$. In case (ii), (7.6) gives $W\le16q\ln(n^a+1)\,m'/L\le16q(a+1)\log n\cdot m'/L$. With $K=16q(a+1)$ we get $W\le K\log n\cdot m'/L$ in both cases, for $n\ge3$.

*Contradiction.* Since $m'\ge L$, (2.3) applies: $\tfrac12\mathrm{SDP}(M')\ge c_5m'/(2\sqrt{\Delta'})$. With (7.8) this gives $c_5/(2\sqrt{\Delta'})<K\log n/L$, that is,
$$\Delta'\ >\ \frac{c_5^2L^2}{4K^2\log^2n}\ =\ \frac{c_5^2\varepsilon^2n^2}{4K^2\beta^4\log^2n}.$$
By (P2), $\Delta'\le\Delta(F)\le C(\beta+\log n)$. If $\beta\ge\log n$, this gives $\beta^5>c_5^2\varepsilon^2n^2/(8CK^2\log^2n)$, i.e. $\beta>c_6\,n^{0.4}(\log n)^{-0.4}$ with $c_6=(c_5^2\varepsilon^2/(8CK^2))^{1/5}$. This is false if $c_0'<c_6$. If $\beta<\log n$, it gives $2C\log n>c_5^2\varepsilon^2n^2/(4K^2\log^6n)$, which is false for $n\ge n_0$. $\square$

*Remarks.*
1. For the count $t/r$ itself, Theorem B gives the larger range $\beta\le c_0n^{0.4}$. The factor $(\log n)^{-0.4}$ is the price of allowing every counting side of forms (i)–(ii). It comes from the factor $1+\ln r$ in (7.3) and $\ln|\mathcal V|$ in (7.6).
2. *General $q$.* Without $q=O(1)$, but with $L\ge6q$, the same computation gives, for $\beta\ge\log n$, the necessary condition $\beta^{2.5}\gtrsim n/(q\log n)$ for a certificate whose counting side has form (ii).
3. The polynomial-size assumptions $r\le n^a$ and $|\mathcal V|\le n^a$ turn $\ln r$ and $\ln|\mathcal V|$ into $O(\log n)$. For a family that is listed explicitly, $r\le t$, so $r\le n^a$ whenever the family has at most $n^a$ members.

### 7.5 A linear-programming relaxation with parity constraints

**Proposition 7.7.** Let $\mathcal K$ be a nonempty family of even covers contained in $F'$, of either parity (for example all of them), each of length at least $k\ge2$. For $E\in\mathcal K$ let $\pi(E)$ be as in §7.1. Let $P(\mathcal K)\subseteq[0,1]^{F'}$ be defined by
$$\sum_{C\in T}(1-e_C)+\sum_{C\in E\setminus T}e_C\ \ge\ 1\qquad\text{for all }E\in\mathcal K\text{ and all }T\subseteq E\text{ with }|T|\not\equiv\pi(E)\pmod2.\tag{7.9}$$
Then $e(x)\in P(\mathcal K)$ for every $x$, so $\mathrm{LP}(\mathcal K)=\min\{\sum_Ce_C:e\in P(\mathcal K)\}$ is a counting side. The uniform point $e\equiv1/k$ lies in $P(\mathcal K)$, hence $\mathrm{LP}(\mathcal K)\le m'/k$. Under Lemma 3.1, $\mathrm{LP}(\mathcal K)\le m'/L$ for every $F'\subseteq F$.

*Proof.* By §7.1, $\sum_{C\in E}e_C(x)\equiv\pi(E)\pmod2$. At a $0/1$ point $e$, the left-hand side of (7.9) is $0$ only if $e$ restricted to $E$ is the indicator of $T$, whose weight $|T|$ has the wrong parity. So $e(x)$ satisfies (7.9). For $e\equiv1/k$, $|E|=s\ge k$ and $|T|=j$, the left-hand side is $j(1-1/k)+(s-j)/k=j(1-2/k)+s/k\ge s/k\ge1$, using $k\ge2$. $\square$

For a single cover $E$, the box constraints and (7.9) describe the convex hull of the $0/1$ vectors on $E$ of parity $\pi(E)$. This is a standard fact, not proved or used here. So $P(\mathcal K)$ has the shape of the linear-programming decoding relaxation of [FWK05], with the covers as parity checks. We have not read [FWK05] and use only the inequalities written here. For odd $E$, the case $T=\emptyset$ of (7.9) is the hitting premise in (7.2). So for the odd covers in $\mathcal K$, $\tau^*\le\mathrm{LP}(\mathcal K)\le m'/k$: adding local parity constraints of this kind keeps the LP value below the packing ceiling $m'/k$.

### 7.6 What is known, and what is not shown

*Known.* For the count of §2.3 the ceiling is in [FKO]: after its Definition 2.3 (§2, p. 5), [FKO] notes "Note that necessarily $tk\le md$". In its notation the $t$ covers have $k$ clauses each and $d$ is the multiplicity, our $r$. This is $t/r\le m/k$, and (3.1) is the same count for subformulas. Proposition 7.2 adds only that integer reasoning from the hitting premises gains at most the factor $1+\ln r$ over it. The step $\tau\le\mathrm H_r\tau^*$ there is the classical bound for set cover [Lov75], [Chv79]. Proposition 7.4 applies the region-growing argument of [LR99] and [GVY96] to the frustration index of a signed graph. Its Step 2 is what makes the argument applicable. Proposition 7.7 is a one-line check.

*Novelty.* We are not aware of statements of the form of Proposition 7.2 (for arbitrary sound derivations from (7.2)), Proposition 7.4 or Proposition 7.7 in the parts we read. These parts are: [FKO] (not read in full for this question); [GKM] (parts of §§1–6 of the HTML version; §9 was read for §6, but not checked for statements of this kind); [HKM] (§1 to part of §3); and [VK05] (first half). We have not read [HKM, §4] or [FWK05]. The novelty of this section is therefore not established.

*Not shown.* The propositions concern the counting sides of §§7.2–7.3 and the LP of §7.5. They do not show that every counting side obtained from a relaxation is limited in this way, and we make no such claim. In particular they do not cover:

1. reasoning that combines the parities of several covers (that each $\sum_{C\in E_i}e_C$ is odd), or that uses the relation $e=e(x)$ itself, since the hitting premises (7.2) discard both; the true value $\min_x\nu_{F'}(x)$ is not bounded by these propositions;
2. lower bounds on $\min_x\nu_{F'}(x)$ proved directly in the variables $x$, for example by sum-of-squares proofs of higher degree in $x$, unless they take the form of Definition 7.3;
3. families with super-polynomial multiplicity, or graphs with super-polynomially many vertices, for which (7.3) and (7.6) give only $(1+\ln r)\,m'/k$ and $16q\ln(|\mathcal V|+1)\,m'/k$.

The probability and the constants in Corollary 7.6 are those of Theorem B, with the same caveats: the variance estimate in (P8) is given in outline, and the constants are shown to exist only.

---

## 8. Numerics

All computations use random 3-CNF formulas as in §2.1 (distinct variables in a clause by rejection, uniform signs), $m=\mathrm{round}(n\cdot n^{e})$ with $e\in\{0.3,0.4\}$, and fixed seeds. Subformulas were produced by heuristic procedures that choose subformulas. These are greedy and local, not optimal over all subformulas, so the numbers are evidence about the constants, not about the worst case. The scripts are in `scripts/` in this repository. Not included there: the check of Lemma 4.2 on 60 stars (§4.2), the numerical evaluation of the first-moment bound (§3.1), and the scripts that turn the JSON outputs into `table.txt` and `cancel_table.md`. The matching value $1/\sqrt2$ (§4.3) can be computed by hand.

Selection procedures: (1) *eigenvector deletion*: repeatedly delete the clauses contributing most to the top eigenvector of $M'$ (or, for the SDP, to the current SDP solution), recomputing in between. (2) *top degree*: keep only clauses inside the top $10\%$ or $30\%$ of variables by degree. (3) *balance*: greedily delete clauses to reduce $I'$, reaching $I'/\sum\deg\approx10^{-3}$. (4) *star* and (5) *ball*: all clauses through a maximum-degree vertex $v$, or inside $N[v]$. (6) *random fraction*: keep each clause with probability $2\%$ or $10\%$. (7) *cancellation*: pairs of clauses sharing a pair $\{x,y\}$ with opposite weight on it, collected vertex-disjointly. Procedures (4)–(7) were used for the SDP only.

### 8.1 Spectral form: $\lambda'/\sqrt{\Delta'/2}$

$n\in\{2000,5000,10000,20000\}$, $\lambda'$ by a sparse eigensolver. The table shows, for each $(n,\beta)$, the minimum over each procedure type of $\lambda'/\sqrt{\Delta'_{\max}/2}$.

| $n$ | $\beta$ | full $F$ | (1) eigenvector deletion | (2) top degree | (3) balance |
|---|---|---|---|---|---|
| 2000 | 9.78 | 1.471 | 1.294 | 0.914 | 1.398 |
| 2000 | 20.9 | 1.623 | 1.450 | 0.988 | 1.504 |
| 5000 | 12.9 | 1.516 | 1.359 | 0.993 | 1.468 |
| 5000 | 30.2 | 1.636 | 1.451 | 1.073 | 1.597 |
| 10000 | 15.9 | 1.496 | 1.355 | 0.955 | 1.388 |
| 10000 | 39.8 | 1.697 | 1.492 | 1.029 | 1.641 |
| 20000 | 19.5 | 1.588 | 1.334 | 1.029 | 1.464 |
| 20000 | 52.5 | 1.677 | 1.472 | 1.087 | 1.670 |

The overall minimum is $0.914$, on a very sparse residue ($m'=61$, $\Delta'_{\max}=4$) from procedure (2). Without (2) the minimum is $1.294$. Normalized by the average degree instead, the per-$(n,\beta)$ minimum under (1) and (3) stays at $1.87$–$1.95$ (individual values go up to about $2.05$). The per-$(n,\beta)$ minima stay in $0.91$–$1.09$ and are not monotone in $n$ ($0.914, 0.993, 0.955, 1.029$ at $\beta=n^{0.3}$ and $0.988, 1.073, 1.029, 1.087$ at $\beta=n^{0.4}$, for $n=2000,\dots,20000$); no downward trend is visible. A matching of disjoint clauses gives ratio exactly $1/\sqrt2$ for every $n$, so the absolute constant $1$ fails at $\Delta'=O(1)$. The proofs use the star bound only up to constants and, in §4, only for $\Delta'\gtrsim n^{0.2}$.

### 8.2 SDP form: $\mathrm{SDP}(M')/(m'/\sqrt{\Delta'})$

$n\in\{300,600,1000,1500\}$, two seeds each. $\mathrm{SDP}(M')$ was solved in every case. A Burer–Monteiro factorization gives a feasible point, hence a lower bound, and a dual certificate gives an upper bound. The relative gap was $\le2.2\times10^{-3}$ in all 240 runs, and SCS agreed to $\le6.5\times10^{-5}$ on 64 instances with $n'\le250$ (`table.txt`) and on the 8 instances from procedure (7) with $n=300$ for which SCS was run (`cancel.json`). The tabulated ratios use the lower bound.

| $n$ | $\beta$ | min ratio, procedures (1)–(6) | min ratio, procedures (1)–(6), $\Delta'\ge10$ | full $F$ (seed 1 / 2) | (7) cancellation, disjoint |
|---|---|---|---|---|---|
| 300 | 5.5 | 2.121 ($\Delta'=2$) | 4.275 | 4.496 / 4.984 | 2.000 / 2.000 |
| 300 | 9.8 | 2.121 ($\Delta'=2$) | 4.025 | 4.484 / 4.401 | 2.000 / 2.000 |
| 600 | 6.8 | 2.121 ($\Delta'=2$) | 4.400 | 4.658 / 5.111 | 2.000 / 2.000 |
| 600 | 12.9 | 2.598 ($\Delta'=3$) | 4.323 | 4.479 / 4.482 | 2.000 / 2.000 |
| 1000 | 7.9 | 2.596 ($\Delta'=3$) | 4.600 | 4.838 / 4.644 | 2.000 / 2.000 |
| 1000 | 15.8 | 2.598 ($\Delta'=3$) | 4.369 | 4.472 / 4.590 | 2.000 / 2.000 |
| 1500 | 9.0 | 2.598 ($\Delta'=3$) | 4.554 | 4.780 / 4.941 | 2.000 / 2.000 |
| 1500 | 18.6 | 3.354 ($\Delta'=5$) | 4.481 | 4.686 / 4.587 | 2.000 / 1.997 |

The overall minimum is $1.997$ ($n=1500$, $\beta=n^{0.4}$, procedure (7), $\Delta'=2$). It includes one pair of clauses on the same 3-set. For $\Delta'\ge10$ the minimum over all procedures is $4.025$ ($n=300$, $\beta=n^{0.4}$, procedure (2)). (The column for $\Delta'\ge10$ excludes (7); with (7) the minimum per row can be lower, e.g. $4.464$ at $n=1500$, $\beta=n^{0.3}$, but stays above $4.025$. Below $\Delta'=10$ values under $4$ occur: at $\Delta'=7$, $3.625$ for procedure (2) and $3.963$–$3.965$ for (6); at $\Delta'=8$, $3.971$ for (2) and $3.986$ for (7).) The ratio for the full $F$ stays at $4.4$–$5.1$.

**Constraints from local structure.** The minima are set by small local configurations whose values can be computed by hand and do not depend on $n$.

- *A single clause.* For unit vectors, $\langle M_C,X\rangle\le3/2$, since the $\pm\frac12$ weights on a triangle always have product $-1/8$, so the triangle is never "balanced". Hence $\mathrm{SDP}(M')\le\frac32m'$ and the ratio is at most $1.5\sqrt{\Delta'}$. A single clause attains $1.5$, so **the constant in (2.3) cannot exceed $1.5$**. Disjoint clauses with $\Delta'=2,3$ give $1.5\sqrt{\Delta'}$ ($2.121$, $2.598$).
- *Two clauses on the same 3-set*, with two pairs cancelling: $\mathrm{SDP}=2$, ratio $\sqrt2\approx1.414$. Such pairs occur with expected number $\Theta(\beta^2/n)$, and one appeared at $n=1500$, $\beta=n^{0.4}$. **Hence the constant cannot exceed $\sqrt2$ whenever such a pair is present.** In the proof these clauses are among the $X$ clauses of (P8).
- *A cancelling pair* (two clauses sharing a pair with opposite weights): a 4-cycle with weights $\pm\frac12$ remains, it is always unbalanced, $\mathrm{SDP}=2\sqrt2$ and $\Delta'=2$, so the ratio is $2.0$.

The condition $m'\ge L$ does not exclude these small ratios, since disjoint unions make $m'$ arbitrarily large. This is consistent with (2.3), whose constant $c_5\approx1/800$ is far below these values. An uncleaned variant of the star construction, $X=(I+2bM')^2$ normalized to unit diagonal, gives ratio $\ge1.574$ except on cancelling pairs ($\ge1.414$). That is $0.15$–$1.00$ times the solved SDP value.

---

## 9. Scope and open problems

**What is proved.** For random 3-CNF in the model of §2.1 with $\beta\le c_0n^{0.4}$, with the probability of Theorem B, no subformula has a certificate of the form of Definitions 2.2–2.3, or of the [GKM, Lemma 9.6] form as read in §6. These are average-case statements about random formulas. The constants are only shown to exist. Section 7 adds, in the range $\beta\le c_0'n^{0.4}(\log n)^{-0.4}$, the same conclusion for certificates whose counting side is of hitting form, or of signed-graph form with labels of bounded size, at polynomial size (Corollary 7.6).

**What is not covered.**

1. *The 2-XOR part of [GKM].* The semirandom improvement in [GKM] uses the refutation of [Wit17]. We have not checked whether it is of SDP form, and it is outside the scope of this note.
2. *A form-independent negative result.* We bound the spectral and SDP *relaxations* of the quadratic part. A lower bound for the true maximum, $\max_{x\in\{\pm1\}^{n'}}\sum_{C\in F'}f_C(x)\ge c\,m'/\sqrt{\Delta'}$ for all $F'$, would show that counting via even covers cannot go below $n^{1.4}$ however the quadratic part is certified. This is open. It resembles Shearer-type bounds for the Max-Cut excess of graphs, of order $\sum_v\sqrt{d_v}$ in the triangle-free case, but here every clause forms a triangle and those bounds do not apply directly.
3. *Other certificate shapes.* Section 7 treats two forms of the counting side (§§7.2–7.3) and one LP (§7.5). Counting sides that use the parities of several covers jointly, or the relation $e=e(x)$, and certificates with higher-degree or non-SDP bounds on the lower-order parts, are not addressed (§7.6).
4. *Finding certificates.* The note concerns existence. The algorithmic question of finding many even covers is separate and is not addressed. (On short even covers in random hypergraphs see [Fei08]; we have not read its full text and do not cite any specific statement from it.)
5. *Rates and constants.* The probability bound is limited by (P7) and the second-moment step (P8), whose variance estimate is given in outline. A sharper bound for $p_L$ is not claimed. The constants are not optimized.
6. *Larger $\beta$ and the regime $\beta\gtrsim\sqrt n$*, where pair codegrees grow and chains of cancellations could matter (§8.2), are outside the scope.
7. *Novelty.* We looked for this statement in eight papers: [FKO], [MT], [GKM, §9], [RRS], [HKMMS], [FO07], [BKNPW] and [SH]. In none of them did we find a theorem stating this limit, nor a negative statement for subformulas or for the SDP form; [FKO] contains the heuristic count for the whole formula (§1, Remark 2.5), and [GKM, §9] uses subformulas and an SDP on the positive side. [RRS, p. 7] states as an open problem whether polynomial-size (weak) refutations exist at densities below those of [FKO]. [WZAAO] study, by a non-rigorous mean-field computation from statistical physics, a related witness criterion; their criterion is stated via the minimum number of violated 3-XOR constraints, not via the count $t/r$ of a family of even covers, so it differs in form from the certificates considered here. The search was not exhaustive, and we have not read [Fei08] in full. For Section 7 see §7.6.

---

## Use of AI

The arguments in this note were developed with Claude (Anthropic). Each proof was checked by a separate model instance that had not seen its construction. The checks led to the corrections listed in the appendix. Numerical checks were run on small instances (Section 8). No human expert has refereed this note.

## References

We give only the bibliographic data we have checked. Titles, authors and years of arXiv items were checked against the arXiv listing, and journal items added in v0.2 against their Crossref records; the title and authors of [FKO] against the title page of the paper. Where only surnames and an identifier are given, the title and full names are omitted because we have not checked them.

- **[BKNPW]** A. S. Bandeira, D. Kunisky, P. Nizić-Nikolac, L. Pesenti, R. Wang. *The hypergraph Moore bound.* arXiv:2607.14068, 2026.
- **[Chv79]** V. Chvátal. *A greedy heuristic for the set-covering problem.* Mathematics of Operations Research 4(3) (1979), 233–235. DOI 10.1287/moor.4.3.233. (Cited for the greedy bound $\tau\le\mathrm H_r\tau^*$.)
- **[Fei08]** U. Feige. *Small linear dependencies for binary vectors of low weight.* In: Building Bridges, Springer, 2008. Full text not checked; the bibliographic data are taken from the publisher's chapter page, rd.springer.com/chapter/10.1007/978-3-540-85221-6_9 (editors and pages not checked). No specific statement of it is used.
- **[FKO]** Uriel Feige, Jeong Han Kim, Eran Ofek. *Witnesses for non-satisfiability of dense random 3CNF formulas.* FOCS 2006, pp. 497–508. DOI 10.1109/FOCS.2006.78 (pages and DOI as recorded by Crossref). (Cited for the shape of the certificate, for the heuristic count in §1.1, p. 4, p. 5 and §3.1, and for "Note that necessarily $tk\le md$" after Definition 2.3 (§7.6); page numbers refer to the version we read.)
- **[FO07]** Feige, Ofek (title and full names not checked). Theory of Computing 3 (2007), Article 2, pp. 25–43. DOI 10.4086/toc.2007.v003a002.
- **[FWK05]** J. Feldman, M. J. Wainwright, D. R. Karger. *Using linear programming to decode binary linear codes.* IEEE Transactions on Information Theory 51(3) (2005), 954–972. DOI 10.1109/TIT.2004.842696. Full text not read; only the shape of the relaxation is referred to.
- **[GKM]** Venkatesan Guruswami, Pravesh K. Kothari, Peter Manohar. *Algorithms and certificates for Boolean CSP refutation: "Smoothed is no harder than Random".* STOC 2022, pp. 678–689, DOI 10.1145/3519935.3519955; arXiv:2109.04415 (2021). Theorem and section numbers refer to the arXiv version of 2023-09-06. (Used: §3 Fact 3.6, §9 Def. 9.3, Lemma 9.6.)
- **[GVY96]** Naveen Garg, Vijay V. Vazirani, Mihalis Yannakakis. *Approximate max-flow min-(multi)cut theorems and their applications.* SIAM Journal on Computing 25(2) (1996), 235–251. DOI 10.1137/S0097539793243016.
- **[HKM]** Jun-Ting Hsieh, Pravesh K. Kothari, Sidhanth Mohanty. *A simple and sharper proof of the hypergraph Moore bound.* arXiv:2207.10850, 2022. (Not to be confused with [HKMMS].)
- **[HKMMS]** Jun-Ting Hsieh, Pravesh K. Kothari, Sidhanth Mohanty, David Munhá Correia, Benny Sudakov. *Small even covers, locally decodable codes and restricted subgraphs of edge-colored Kikuchi graphs.* arXiv:2401.11590, 2024.
- **[Lov75]** L. Lovász. *On the ratio of optimal integral and fractional covers.* Discrete Mathematics 13(4) (1975), 383–390. DOI 10.1016/0012-365X(75)90058-8.
- **[LR99]** Tom Leighton, Satish Rao. *Multicommodity max-flow min-cut theorems and their use in designing approximation algorithms.* Journal of the ACM 46(6) (1999), 787–832. DOI 10.1145/331524.331526.
- **[MT]** Sebastian Müller, Iddo Tzameret. *Short propositional refutations for dense random 3CNF formulas.* arXiv:1101.3970 (2011); LICS 2012, pp. 501–510, DOI 10.1109/LICS.2012.60.
- **[RRS]** Prasad Raghavendra, Satish Rao, Tselil Schramm. *Strongly refuting random CSPs below the spectral threshold.* arXiv:1605.00058, 2016 (the remark on p. 7 is cited).
- **[SH]** Alexander Schmidhuber, Matthew B. Hastings. *A spectral proof of the hypergraph Moore bound.* arXiv:2607.26028, 2026.
- **[VK05]** Pascal O. Vontobel, Ralf Koetter. *Graph-cover decoding and finite-length analysis of message-passing iterative decoding of LDPC codes.* arXiv:cs/0512078, 2005.
- **[Wit17]** As cited in [GKM]; see [GKM] for the reference.
- **[WZAAO]** Lu-Lu Wu, Hai-Jun Zhou, Mikko Alava, Erik Aurell, Pekka Orponen. *Witness of unsatisfiability for a random 3-satisfiability formula.* arXiv:1303.2413, 2013.

---

## Appendix: Corrections from the independent checks

Each line gives the point raised by an independent check and how it is reflected above.

1. Notation clash: $d$ was used both for the degree and for the multiplicity of a certificate. Now the multiplicity is $r$, and $d,d_v$ are degrees (§2.1).
2. In Lemma 4.2, the $+b^2$ term follows from $s^2=1$ alone. The superfluous "balanced triangle" assumption is removed (§4.2).
3. $E_v$ is defined precisely: the absolute weight that clauses not containing $v$ put on pairs in the support of $y^{(v)}$ (§4.2).
4. Cleaning removes **all** star clauses containing a bad neighbour, not just one of them. Lemma 4.1 records why this keeps the computation exact (§4.1).
5. "Neighbours of codegree $\ge2$" and "neighbours shared by two star clauses" are the same notion. Pair codegrees are bounded via (P3), so cleaning removes $O(1)$ clauses (§3.2, Lemma 4.1).
6. The density bound is over subsets of **variables**, not subsets of $F$ (P6).
7. The expectation in (P4) includes the term $O(\beta^2/n)$ for two clauses on the same 3-set, and its failure probability is $O(n^{-0.2})$ (§3.2).
8. The uniformity of the $E_v$ bound over arbitrary $F'$ rests on $E_v(F')\le E_v(F)$ and on conditional independence given the clauses at $v$. This is now stated explicitly ((P5), (4.1)).
9. In Lemma 5.1, common neighbours $\mathrm{cn}$ are counted excluding the third variable of the clause. The coefficient $2$ is not needed, which gives $\sum_vE_v\le24m'$ (§5.2, (P7)).
10. The failure probability in (P7) is written with the constant $C_8$ and powers of $c_0$: $O(\beta^{17}/n^7)=O(c_0^{17}n^{-0.2})$, instead of the shorthand "$(n^{-0.2})^8n^{1.4}$".
11. The number of clauses removed from all three stars is bounded by second-moment concentration, not by Markov's inequality, with $c_0$ small relative to $\varepsilon$ (P8, §5.3).
12. The misprint "$O(\beta^3/n+\log n)=O(c_0^3n^{0.2})$" is corrected to $O(c_0^3n^{0.2})+O(\log n)$ (P8).
13. The maximum degree bound is $\Delta(F)\le C(\beta+\log n)$, so that $\beta<\log n$ is covered (P2, §5.4).
14. The probability is stated as $1-O(n^{-0.2})-p_L$, with $p_L$ explicit and the condition under which the total is $O(n^{-0.2})$ (Theorem B, Lemma 3.1).
15. In the dense case of the SDP argument, $\sum_vd_v=3m'-O(n')$ (after cleaning), not $3m'$ (§5.3, remark).
16. The sparse case of the SDP form, left open earlier, is closed by the uniform argument of §5. That argument was then checked independently, and no case distinction or density bound is needed.
17. The explicit constants $c\le1/96$ and $c_5=1/768\approx1/800$ were added, together with the inequality $2b-b^2\ge b$ used to get them (§5.4).
18. The extra coordinate $x_0$ for the linear part is handled by a block-diagonal extension, which was checked to be feasible (§2.3, §5.1).
19. Replacing $n'$ by $n$ in the spectral condition only strengthens it, and the same negative result holds. This is now stated (§2.3).
20. The scope is now stated: certificates of the formalized FKO form, random 3-CNF in the average case, with the stated probability. The correspondence with the original [FKO] witness is listed as not checked (§0, §2.3).
21. The star bound holds only up to constants ($\lambda'/\sqrt{\Delta'/2}=1/\sqrt2$ for disjoint clauses). The proof of Theorem A uses it only for $\Delta'\gtrsim n^{0.2}$ (§4.3, §8.1).
22. The constant in (2.3) cannot exceed $1.5$ (single clause), or $\sqrt2$ when two clauses lie on the same 3-set. The condition $m'\ge L$ does not exclude these configurations. This is now noted, and in the proof such clauses are counted in $X$ (§8.2, §5.3).
23. "GKM form" is restricted to the certificate in the sketch of [GKM, Lemma 9.6], and the [Wit17] 2-XOR component is stated to be outside the scope (§6, §9).
24. For the length bound, "first-moment bound" is used instead of "converse Moore bound" (§3.1).
25. The length argument is written out in full inside the note, including the treatment of mixed-length families and of every multiplicity $r$ ((3.1), §3.1).

Items 26–33 come from the check of the claims, before Section 7 was written. Items 34–40 come from the check of the text of Section 7.

26. Corollary 7.6: the probability is stated as $1-O(n^{-0.2})-p_L$, with $p_L$ from Lemma 3.1. An earlier draft wrote only $1-O(n^{-0.2})$ (§7.4).
27. Corollary 7.6: the assumptions $q=O(1)$ and $k\ge6q$ (for Proposition 7.4), and $r\le n^a$ and $|\mathcal V|\le n^a$ (polynomial size), are stated. For general $q$ the condition is $\beta^{2.5}\gtrsim n/(q\log n)$ (§7.4, Remark 2).
28. Corollary 7.6: (2.3) holds only for subformulas with $m'\ge L$. A positive counting side yields an odd even cover inside $F'$, hence $m'\ge L$. This step is now written out (§7.4).
29. Remark 7.5: the Kikuchi example with single-clause labels is read as the bipartite graph between levels $\ell$ and $\ell+1$; a single level cannot carry the three variables of a clause, since $|S\triangle T|$ is even. Proposition 7.4 itself is for arbitrary $G$ and is unaffected.
30. Proposition 7.7: an earlier draft used the uniform point $2/k$ (feasible for $k\ge4$) and the bound $2m'/k$. The point $1/k$ is also feasible and gives $m'/k$ (§7.5).
31. Scope: the claims of Section 7 are restricted to the forms defined there. An earlier draft described them as a limit for every relaxation-based count, which is not shown (§7.6).
32. Known part: the bound $t/r\le m/k$ for the count of §2.3 is in [FKO] ("Note that necessarily $tk\le md$") and is attributed to it (§7.6).
33. Definition 7.1 states the certificate condition with a general counting side ($W>\tfrac12(I'+\mathrm{SDP}(M'))$). The check read the condition in this way; constant factors change only the constants (§7.1).
34. Definition 2.1 said "Only the even-cover property is used below", which is false once Section 7 is added. It now says that Sections 3–6 use only the even-cover property and that Section 7 uses the sign condition of §7.1 (§2.3).
35. Corollary 7.6: the proof now checks the assumption $k\ge6q$ of Proposition 7.4 (from $k\ge L\ge6q$) before it uses (7.6) (§7.4).
36. The abstract and the opening of Section 7 state that the $O(\log n)\cdot m'/k$ bound needs labels of bounded size, and that the density statement holds with the probability of Theorem B.
37. §7.1 now also states that an even cover with $\sigma(E)=+1$ has an even number of XOR-violated clauses for every $x$; Proposition 7.7 uses this.
38. The opening of Section 7 states which $k$ is meant: for Proposition 7.4, the length of the shortest odd even cover contained in $F'$.
39. Remark 7.5(3): "exponentially large graphs" is replaced by "super-polynomially large graphs".
40. Proposition 7.2: the superfluous condition $k\ge2$ is removed from the proof (§7.2).
