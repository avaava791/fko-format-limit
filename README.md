# A limit for Feige–Kim–Ofek type certificates for random 3-CNF, even on subformulas

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24646659.svg)](https://doi.org/10.5281/zenodo.24646659)

**Result.** For a random 3-CNF with n variables and m = βn clauses, there is a constant c₀ > 0 such that, if β ≤ c₀·n^{0.4}, then with high probability **no subformula** admits a refutation certificate of the Feige–Kim–Ofek form: a family of inconsistent even covers (each clause used at most r times) whose count beats r·(imbalance + a bound on the quadratic part)/2, where the quadratic part is bounded either by a top eigenvalue (spectral form) or by the value of the unit-diagonal semidefinite program (SDP form). It also applies, up to constants, to the certificate used in the sketch of [GKM, Lemma 9.6] (Guruswami–Kothari–Manohar), not to the [Wit17] 2-XOR part. See `manuscript.md`, Section 2, for the exact statement and the probability bound.

This is **a negative result for certificates of this form**, proved within that model. It says nothing about other refutation methods, about algorithms for finding certificates, or about computational complexity classes.

## Status
- Every step is a proof on paper, except the variance estimate in (P8) and Remark 2.5, which are given in outline. Each proof was checked by a separate model instance that had not seen its construction (all steps correct, with corrections that are applied and listed in the appendix of the manuscript). **No human expert has refereed this note.**
- Open or unchecked: the correspondence of the definitions with every variant in the original FKO paper; the variance estimate in step (P8) is given in outline; the 2-XOR part used in GKM's semirandom improvement is out of scope; a form-independent negative result (a lower bound on the true maximum of the quadratic part) is open.
- Novelty: we are not aware of this statement in the parts we read of eight papers (FKO, Müller–Tzameret, GKM §9, Raghavendra–Rao–Schramm, Hsieh–Kothari–Mohanty–Munhá Correia–Sudakov, Feige–Ofek 2007, Bandeira–Kunisky–Nizić-Nikolac–Pesenti–Wang, Schmidhuber–Hastings; see the References of `manuscript.md`). FKO contains a heuristic count for the whole formula (FKO §1.1), which the manuscript attributes to it. The search was not exhaustive.
- Numerics on small instances (n ≤ 20000 for the spectral form, n ≤ 1500 for the SDP form, greedy heuristic procedures that choose subformulas) agree with the statement; they are not a substitute for the proof.

## Contents
- `manuscript.md`: the note (English), with a table of claims and their status at the beginning
- `summary_ja.md`: a summary in Japanese
- `scripts/spectral/`: `c2v.py` (λ′/√(Δ′/2) on subformulas chosen by heuristic procedures) and its outputs (`r*.json`, `table.txt`). Run: `python c2v.py <n> <out.json> [0.3,0.4]`
- `scripts/sdp/`: `sdp.py` (SDP(M′)/(m′/√Δ′), Burer–Monteiro lower bound with a dual certificate), `cancel.py` (subformulas made of pair-cancelling clauses), `runall.sh`, and outputs. Run: `python sdp.py <n> <exponent> <seed> <out.json>`; `PYTHON=... ./runall.sh 300 600`; `python cancel.py` (no arguments; n ∈ {300, 600, 1000, 1500} is fixed in the script; writes `cancel.json` to the current directory)
- Requirements: Python 3 with NumPy and SciPy (all scripts); `cvxpy` with the SCS solver is required by `sdp.py` (cross-check on subformulas with n′ ≤ 250, which always occur) and by `cancel.py`
- Not included: the scripts that turn the JSON outputs into `table.txt` and `cancel_table.md`, and the numerics for the check of Lemma 4.2 on 60 stars and for the first-moment bound (§3.1 of the manuscript)
- `records/README.md`: what is and is not included

## Author
avaava791 (independent).

## Use of AI
The arguments, code and this note were developed with Claude (Anthropic). Each proof was checked by a separate model instance that had not seen its construction, and numerical checks were run on small instances. No human expert has refereed this note.

## License
- Note and documents (`manuscript.md`, `summary_ja.md`, all `*.md`): CC BY 4.0 (`LICENSE-TEXT`)
- Scripts (`scripts/**/*.py`, `*.sh`): Apache License 2.0 (`LICENSE`). Data produced by the scripts (`*.json`, `table.txt`): CC BY 4.0

## Citation
See `CITATION.cff`.

Archived on Zenodo: this version (v0.1.0), DOI [10.5281/zenodo.24646659](https://doi.org/10.5281/zenodo.24646659); all versions, DOI [10.5281/zenodo.24646658](https://doi.org/10.5281/zenodo.24646658).
