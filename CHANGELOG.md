# Changelog

All notable changes to this repository are listed here. Versions follow the Zenodo releases.

## [0.2.0] - 2026-12-01

### Added
- `manuscript.md`, Section 7, "A ceiling for two relaxation-based forms of the counting side":
  - Definition 7.1: counting sides and generalized certificates ($W>\tfrac12(I'+\mathrm{SDP}(M'))$).
  - Proposition 7.2 (hitting form): every counting side derived soundly from the premises "each cover contains a violated clause" satisfies $W\le\tau\le\mathrm H_r\tau^*\le(1+\ln r)\,m'/k$.
  - Proposition 7.4 (signed-graph form): for a clause-labelled signed graph with a lift and labels of size $\le q$, with $k\ge6q$, the counting side is at most $16q\ln(|\mathcal V|+1)\,m'/k$.
  - Corollary 7.6: with (2.3), for $\beta\le c_0'n^{0.4}(\log n)^{-0.4}$, $q=O(1)$ (labels of bounded size) and polynomial size, no subformula has a certificate with such a counting side; probability $1-O(n^{-0.2})-p_L$.
  - Proposition 7.7: the LP relaxation with local parity constraints of the covers has value at most $m'/k$.
  - §7.6: the known part (the bound $tk\le md$ of [FKO]), the parts of the literature read, and what is not shown.
- References [Chv79], [FWK05], [GVY96], [HKM], [LR99], [Lov75], [VK05].
- Appendix items 26–40: corrections from the two independent checks of Section 7. Items 26–33 come from the check of the claims, and items 34–40 from the check of the text.
- `CHANGELOG.md`.

### Changed
- Definition 2.1: the sentence "Only the even-cover property is used below." now reads "Sections 3–6 use only the even-cover property; Section 7 uses the sign condition in the form stated in §7.1."
- Old Section 7 (Numerics) is now Section 8, and old Section 8 (Scope and open problems) is now Section 9; cross-references updated.
- Abstract, §0 table (rows 8–11 and the Novelty row), §1 Organization, and §9 (What is proved; items 3 and 7) updated for Section 7.
- `README.md`, `README_ja.md`, `summary_ja.md`: a paragraph on v0.2, the status of Section 7, the Zenodo line.
- `CITATION.cff`: version 0.2.0, abstract, keyword.

### Not changed
- Theorems A and B, Corollary C, their proofs, and the scripts and their outputs.

## [0.1.0] - 2026-11-29

- Initial release. Zenodo DOI 10.5281/zenodo.24646659 (all versions: 10.5281/zenodo.24646658).
