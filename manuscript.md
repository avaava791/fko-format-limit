# A density limit for FKO-type certificates of unsatisfiability of random 3-CNF, with subformulas allowed

**Author:** avaava791

**Abstract.** Feige, Kim and Ofek (FKO) showed that a random 3-CNF formula with $n$ variables and $m \ge C n^{1.4}$ clauses has, with high probability, a polynomial-size certificate of unsatisfiability built from a family of contradicting even covers together with a bound on a quadratic form. Guruswami, Kothari and Manohar (GKM) use certificates of the same shape, with the quadratic part bounded by a semidefinite program, in the smoothed setting. We ask whether a certificate of this shape can exist at lower density, even if the certifier may first pass to an arbitrary subformula. For the two forms we consider (the quadratic part bounded by the largest eigenvalue, or by the unit-diagonal SDP value) the answer is no. There is a constant $c_0>0$ such that for $m=\beta n$ with $\beta\le c_0 n^{0.4}$, with probability $1-O(n^{-0.2})$, up to the failure probability of a first-moment bound on short even covers, which we state explicitly, no subformula admits such a certificate. The main tool is a family of "star" test vectors, one per variable, which give the lower bound $\mathrm{SDP}(M')\ge c_5\, m'/\sqrt{\Delta'}$ for every subformula with $m'$ clauses and maximum degree $\Delta'$. The argument also applies to the certificates used in the sketch of [GKM, Lemma 9.6]. This is a negative result for certificates of this form. It says nothing about other refutation methods, and a lower bound for the true maximum of the quadratic part, independent of how it is certified, remains open.

---

## 0. Claims and status

"Independent check" below means a check by a separate model instance that had not seen the construction of the argument. It is **not** refereeing by a human expert; no human expert has refereed this note. "Numerics" means computations on small random instances (Section 7). They are evidence, not proofs.

| # | Claim | Proof on paper | Independent check | Numerics | Assumptions | Not checked / caveats |
|---|---|---|---|---|---|---|
| 1 | Lemma 3.1: whp every even cover of $F$ has length $\ge L=\varepsilon n/\beta^2$ | yes (§3) | yes, twice (one check carried it out in full, a later one re-derived it) | the first-moment bound was evaluated numerically: the threshold is $\approx 0.10\, n/\beta^2$ | $\beta\le n^{1/2-\delta}$; failure probability $p_L=O(\beta^2\log n/n)+O(n^{-1})$ | a sharper rate for $p_L$ is not claimed |
| 2 | Lemma 3.2: whp properties (P2)–(P8) of $F$ (degrees, codegrees, $E_v$, density, common neighbours, the count $X$) | yes (§3.2) | yes, with corrections (Appendix) | no | $\beta\le c_0 n^{0.4}$ | (P8): the variance estimate is given in outline only |
| 3 | Lemma 4.2 (star test vector): $\lambda'\ge\sqrt{d/2}-1/4-E_v/(4d)$ | yes (§4) | yes | the identity was checked directly on 60 stars ($n=400,\ \beta=8$) | cleaned star (Lemma 4.1) | — |
| 4 | Theorem A (spectral form, subformulas allowed) | yes (§4.3), also a consequence of Theorem B | yes, with corrections | subformulas chosen by heuristic procedures, $n\le 20000$ (§7.1) | $\beta\le c_0n^{0.4}$; the formalization of Definition 2.2 | that Definition 2.2 matches every variant in [FKO] was not checked (the original FKO paper was not read by the checker) |
| 5 | Theorem B (SDP form, subformulas allowed), $\mathrm{SDP}(M')\ge c_5 m'/\sqrt{\Delta'}$ for all $F'$ with $m'\ge L$ | yes (§5) | yes, with corrections | SDP solved on subformulas chosen by heuristic procedures, $n\le1500$ (§7.2) | $\beta\le c_0n^{0.4}$; probability $1-O(n^{-0.2})-p_L$ | as in 2 for (P8) |
| 6 | Corollary C (certificates of [GKM, §9]) | yes (§6) | yes (the checker read [GKM, §3 Fact 3.6, §9]) | no | the reading of [GKM, §9] stated in §6 | the semirandom improvement in [GKM] that uses the 2-XOR refutation of [Wit17] is **not** covered |
| 7 | Remark 2.5 (no subformula: $I(F)=\Theta(n\sqrt\beta)$ already suffices) | outline (§2.4) | carried out within the first check, not re-checked | no | certificate for $F$ itself | — |
| — | Novelty | — | — | — | — | searched only in the eight papers listed in §8.7 ([FKO], [MT], [GKM, §9], [RRS], [HKMMS], [FO07], [BKNPW], [SH]); not exhaustive. [FKO] contains a heuristic count for the whole formula (§1, Remark 2.5); we are not aware of a statement of this limit as a theorem |

---

## 1. Introduction

Let $F$ be a random 3-CNF formula with $n$ variables and $m=\beta n$ clauses. For $\beta$ above the satisfiability threshold, $F$ is unsatisfiable with high probability, and one asks for short certificates of this fact. Feige, Kim and Ofek [FKO] gave polynomial-size certificates of unsatisfiability for $m\ge C n^{1.4}$, i.e. $\beta \ge C n^{0.4}$, below the density $n^{1.5}$ at which spectral refutation is known to be efficient [FO07]. Their certificate has two parts:

1. a family of $t$ *contradicting even covers* $E_1,\dots,E_t$, i.e. sets of clauses in which every variable occurs an even number of times and whose signs have the parity property of [FKO], so that every assignment violates a "defect" in each cover; each clause is used in at most $r$ of the covers;
2. a bound, by quantities that can be checked in polynomial time, on how many such defects any assignment can absorb. These are a linear "imbalance" term $I$ and a quadratic term bounded spectrally by $\lambda\, n$, where $\lambda$ is the largest eigenvalue of a matrix built from the formula.

The certificate is valid when $t > r(I+\lambda n)/2$ (in the normalization of §2). GKM [GKM, §9] use certificates of the same shape. There the linear part is bounded by $\|B\|_1$, the quadratic part by an SDP relaxation of the $\infty\to1$ norm, and the cubic part by disjoint even covers ("ideal FKO witnesses", [GKM, Def. 9.3]). In the smoothed setting the certifier also guesses a subformula $\psi'$.

**Why $n^{1.4}$.** The exponent can be read off from a simple accounting. All even covers of $F$ are long: whp none has fewer than $L=\varepsilon n/\beta^2$ clauses (Lemma 3.1). Since each clause is used at most $r$ times, $tL\le rm$. If the right-hand side is as large as for the whole formula, $I(F)=\Theta(n\sqrt\beta)$ and (for $\beta\gg\log n$) $\lambda(F)=\Theta(\sqrt\beta)$, the inequality $t>r(I+\lambda n)/2$ forces $\varepsilon n^2\sqrt\beta/\beta^2\lesssim \beta n$, i.e. $\beta^{2.5}\gtrsim n$, which is $\beta\gtrsim n^{0.4}$ (Remark 2.5). This accounting is already in [FKO] as a heuristic for the whole formula: [FKO, §1.1, p. 4] estimates that the method can "potentially work" for $\beta>n^{2/5}$, [FKO, p. 5] notes that necessarily $tk\le md$ (in its notation), and [FKO, §3.1] calls $\beta=n^{0.4}$ the smallest value of interest (page numbers refer to the version we read). Remark 2.5 writes this count out for $F$ itself (in outline; Theorem B with $F'=F$ gives it rigorously); what this note adds is the version for subformulas and for the SDP form.

**The question.** Unsatisfiability of $F$ follows from that of any subformula $F'\subseteq F$, and a certifier may present the certificate for a well-chosen $F'$. On a subformula the imbalance $I(F')$ can be made $0$ by keeping sign-balanced clauses, and the eigenvalue $\lambda(F')$ could in principle be much smaller than $\sqrt{m'/n'}$. The naive bound $\lambda(F')\gtrsim m'/(n'\Delta)$ from the trace only shows that no certificate exists for $\beta\lesssim n^{1/3}$. We ask:

> *Can a certificate of FKO form exist below density $n^{1.4}$, if the certifier may choose the subformula?*

**Result.** No, for both the spectral form and the SDP form (Theorems A and B), with probability $1-O(n^{-0.2})$ up to the explicit failure probability of Lemma 3.1. The key estimate is that **every** subformula $F'$ of $F$ that is long enough to contain an even cover satisfies $\mathrm{SDP}(M')\ge c_5\, m'/\sqrt{\Delta'}$ (hence $\lambda'n'\ge c_5m'/\sqrt{\Delta'}$). The lower bound is witnessed by one star vector per variable (Section 5). Since $\Delta'\le\Delta(F)=O(\beta+\log n)$ while the certificate needs $\mathrm{SDP}(M')<2m'/L$, we get $\sqrt{\Delta'}\gtrsim L$, which again forces $\beta^{2.5}\gtrsim n$.

This is a negative result for certificates of this form. It does not bound other refutation methods. It also leaves open whether the *true* maximum of the quadratic part (rather than its spectral or SDP bound) can be small on some subformula (Section 8).

**Organization.** Section 2 fixes the model, the matrices and the two certificate forms, and states the results. Section 3 proves that even covers are long and collects the other high-probability properties of $F$ we use. Section 4 introduces the star test vector and proves Theorem A. Section 5 proves Theorem B. Section 6 applies it to the certificates of [GKM, §9]. Section 7 reports numerics, and Section 8 discusses scope and open problems. The appendix lists the corrections made after the independent checks.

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

**Definition 2.1 (even cover).** An *even cover* is a nonempty set of clauses in which every variable occurs an even number of times. Its *length* is its number of clauses. A *contradicting* even cover is an even cover with the sign-parity property of [FKO]. Only the even-cover property is used below.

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

The constants are only shown to exist. We do not optimize them. The value $c_5=1/768$ comes from the choice $c=1/96$ in §5. The numerics in §7 show that the best possible constant in (2.3) is at most $1.5$ (attained by a single clause) and at most $\sqrt2$ when two clauses lie on the same 3-set.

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

For $\beta<\log n$ the second case is empty. Whether $\beta$ is below the satisfiability threshold plays no role. The proof uses Lemma 4.2 only in the regime $\Delta'\gtrsim n^{0.2}$. In the regime $\Delta'=O(1)$ the absolute constant in $\lambda'\ge\sqrt{\Delta'/2}$ can fail: a matching of disjoint clauses has $\lambda'=1/2$ and $\Delta'=1$, ratio $1/\sqrt2$ (see §7.1). The statement is therefore up to constants.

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

## 7. Numerics

All computations use random 3-CNF formulas as in §2.1 (distinct variables in a clause by rejection, uniform signs), $m=\mathrm{round}(n\cdot n^{e})$ with $e\in\{0.3,0.4\}$, and fixed seeds. Subformulas were produced by heuristic procedures that choose subformulas. These are greedy and local, not optimal over all subformulas, so the numbers are evidence about the constants, not about the worst case. The scripts are in `scripts/` in this repository. Not included there: the check of Lemma 4.2 on 60 stars (§4.2), the numerical evaluation of the first-moment bound (§3.1), and the scripts that turn the JSON outputs into `table.txt` and `cancel_table.md`. The matching value $1/\sqrt2$ (§4.3) can be computed by hand.

Selection procedures: (1) *eigenvector deletion*: repeatedly delete the clauses contributing most to the top eigenvector of $M'$ (or, for the SDP, to the current SDP solution), recomputing in between. (2) *top degree*: keep only clauses inside the top $10\%$ or $30\%$ of variables by degree. (3) *balance*: greedily delete clauses to reduce $I'$, reaching $I'/\sum\deg\approx10^{-3}$. (4) *star* and (5) *ball*: all clauses through a maximum-degree vertex $v$, or inside $N[v]$. (6) *random fraction*: keep each clause with probability $2\%$ or $10\%$. (7) *cancellation*: pairs of clauses sharing a pair $\{x,y\}$ with opposite weight on it, collected vertex-disjointly. Procedures (4)–(7) were used for the SDP only.

### 7.1 Spectral form: $\lambda'/\sqrt{\Delta'/2}$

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

### 7.2 SDP form: $\mathrm{SDP}(M')/(m'/\sqrt{\Delta'})$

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

## 8. Scope and open problems

**What is proved.** For random 3-CNF in the model of §2.1 with $\beta\le c_0n^{0.4}$, with the probability of Theorem B, no subformula has a certificate of the form of Definitions 2.2–2.3, or of the [GKM, Lemma 9.6] form as read in §6. These are average-case statements about random formulas. The constants are only shown to exist.

**What is not covered.**

1. *The 2-XOR part of [GKM].* The semirandom improvement in [GKM] uses the refutation of [Wit17]. We have not checked whether it is of SDP form, and it is outside the scope of this note.
2. *A form-independent negative result.* We bound the spectral and SDP *relaxations* of the quadratic part. A lower bound for the true maximum, $\max_{x\in\{\pm1\}^{n'}}\sum_{C\in F'}f_C(x)\ge c\,m'/\sqrt{\Delta'}$ for all $F'$, would show that counting via even covers cannot go below $n^{1.4}$ however the quadratic part is certified. This is open. It resembles Shearer-type bounds for the Max-Cut excess of graphs, of order $\sum_v\sqrt{d_v}$ in the triangle-free case, but here every clause forms a triangle and those bounds do not apply directly.
3. *Other certificate shapes.* Certificates that do not count via contradicting even covers with bounded multiplicity, or that use higher-degree or non-SDP bounds on the lower-order parts, are not addressed.
4. *Finding certificates.* The note concerns existence. The algorithmic question of finding many even covers is separate and is not addressed. (On short even covers in random hypergraphs see [Fei08]; we have not read its full text and do not cite any specific statement from it.)
5. *Rates and constants.* The probability bound is limited by (P7) and the second-moment step (P8), whose variance estimate is given in outline. A sharper bound for $p_L$ is not claimed. The constants are not optimized.
6. *Larger $\beta$ and the regime $\beta\gtrsim\sqrt n$*, where pair codegrees grow and chains of cancellations could matter (§7.2), are outside the scope.
7. *Novelty.* We looked for this statement in eight papers: [FKO], [MT], [GKM, §9], [RRS], [HKMMS], [FO07], [BKNPW] and [SH]. In none of them did we find a theorem stating this limit, nor a negative statement for subformulas or for the SDP form; [FKO] contains the heuristic count for the whole formula (§1, Remark 2.5), and [GKM, §9] uses subformulas and an SDP on the positive side. [RRS, p. 7] states as an open problem whether polynomial-size (weak) refutations exist at densities below those of [FKO]. [WZAAO] study, by a non-rigorous mean-field computation from statistical physics, a related witness criterion; their criterion is stated via the minimum number of violated 3-XOR constraints, not via the count $t/r$ of a family of even covers, so it differs in form from the certificates considered here. The search was not exhaustive, and we have not read [Fei08] in full.

---

## Use of AI

The arguments in this note were developed with Claude (Anthropic). Each proof was checked by a separate model instance that had not seen its construction. The checks led to the corrections listed in the appendix. Numerical checks were run on small instances (Section 7). No human expert has refereed this note.

## References

We give only the bibliographic data we have checked. Titles, authors and years of arXiv items were checked against the arXiv listing; the title and authors of [FKO] against the title page of the paper. Where only surnames and an identifier are given, the title and full names are omitted because we have not checked them.

- **[BKNPW]** A. S. Bandeira, D. Kunisky, P. Nizić-Nikolac, L. Pesenti, R. Wang. *The hypergraph Moore bound.* arXiv:2607.14068, 2026.
- **[FKO]** Uriel Feige, Jeong Han Kim, Eran Ofek. *Witnesses for non-satisfiability of dense random 3CNF formulas.* FOCS 2006, pp. 497–508. DOI 10.1109/FOCS.2006.78 (pages and DOI as recorded by Crossref). (Cited for the shape of the certificate and for the heuristic count in §1.1, p. 4, p. 5 and §3.1; page numbers refer to the version we read.)
- **[Fei08]** U. Feige. *Small linear dependencies for binary vectors of low weight.* In: Building Bridges, Springer, 2008. Full text not checked; the bibliographic data are taken from the publisher's chapter page, rd.springer.com/chapter/10.1007/978-3-540-85221-6_9 (editors and pages not checked). No specific statement of it is used.
- **[FO07]** Feige, Ofek (title and full names not checked). Theory of Computing 3 (2007), Article 2, pp. 25–43. DOI 10.4086/toc.2007.v003a002.
- **[GKM]** Venkatesan Guruswami, Pravesh K. Kothari, Peter Manohar. *Algorithms and certificates for Boolean CSP refutation: "Smoothed is no harder than Random".* STOC 2022, pp. 678–689, DOI 10.1145/3519935.3519955; arXiv:2109.04415 (2021). Theorem and section numbers refer to the arXiv version of 2023-09-06. (Used: §3 Fact 3.6, §9 Def. 9.3, Lemma 9.6.)
- **[HKMMS]** Jun-Ting Hsieh, Pravesh K. Kothari, Sidhanth Mohanty, David Munhá Correia, Benny Sudakov. *Small even covers, locally decodable codes and restricted subgraphs of edge-colored Kikuchi graphs.* arXiv:2401.11590, 2024.
- **[MT]** Sebastian Müller, Iddo Tzameret. *Short propositional refutations for dense random 3CNF formulas.* arXiv:1101.3970 (2011); LICS 2012, pp. 501–510, DOI 10.1109/LICS.2012.60.
- **[RRS]** Prasad Raghavendra, Satish Rao, Tselil Schramm. *Strongly refuting random CSPs below the spectral threshold.* arXiv:1605.00058, 2016 (the remark on p. 7 is cited).
- **[SH]** Alexander Schmidhuber, Matthew B. Hastings. *A spectral proof of the hypergraph Moore bound.* arXiv:2607.26028, 2026.
- **[WZAAO]** Lu-Lu Wu, Hai-Jun Zhou, Mikko Alava, Erik Aurell, Pekka Orponen. *Witness of unsatisfiability for a random 3-satisfiability formula.* arXiv:1303.2413, 2013.
- **[Wit17]** As cited in [GKM]; see [GKM] for the reference.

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
21. The star bound holds only up to constants ($\lambda'/\sqrt{\Delta'/2}=1/\sqrt2$ for disjoint clauses). The proof of Theorem A uses it only for $\Delta'\gtrsim n^{0.2}$ (§4.3, §7.1).
22. The constant in (2.3) cannot exceed $1.5$ (single clause), or $\sqrt2$ when two clauses lie on the same 3-set. The condition $m'\ge L$ does not exclude these configurations. This is now noted, and in the proof such clauses are counted in $X$ (§7.2, §5.3).
23. "GKM form" is restricted to the certificate in the sketch of [GKM, Lemma 9.6], and the [Wit17] 2-XOR component is stated to be outside the scope (§6, §8).
24. For the length bound, "first-moment bound" is used instead of "converse Moore bound" (§3.1).
25. The length argument is written out in full inside the note, including the treatment of mixed-length families and of every multiplicity $r$ ((3.1), §3.1).
