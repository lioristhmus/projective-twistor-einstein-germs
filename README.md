# A Projective Twistor Correspondence for Local Analytic Einstein Germs

**Lior Isthmus** · [ORCID](https://orcid.org/0009-0004-7908-9876) · Paper v1.2 · 16 December 2026

**[Start with the illustrated overview · 9 pages](overview/analytic-einstein-overview-v1.0.pdf)** · [Overview sources](overview/)

**[Read the paper (PDF)](release/paper-v1.2/manuscript.pdf)** · **[Lean 4 formalization](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean)** · **[Proof blueprint](release/paper-v1.2/lean/BLUEPRINT-9.12.md)** · [Theorem index](release/paper-v1.2/lean/blueprint/manuscript.md)

[Zenodo DOI 10.5281/zenodo.25309051](https://doi.org/10.5281/zenodo.25309051) · [Hexagon 2611.00123v3](https://hexagonmath.org/2611.00123v3)

The paper solves the gravitational googly problem for local analytic Einstein
germs. Two independent analytic Čech classes on a single flat twistor germ
encode the two chiral curvature records. A convergent projective twistor
correspondence recovers every marked four-dimensional local analytic Einstein
germ for each prescribed numerical cosmological constant, including zero, and
every algebraic Weyl type.

<img src="overview/figures/physical-sky.png" alt="Incidence relates a point to the null rays in its sky." width="590">

*The sky of a point.* A holomorphic optical section near the whole sky gives the same density at the point along every null ray through it.

## Paper and formal proofs

The solution has been formalized and machine-verified in Lean 4. Theorem 2.4
gives the geometric correspondence. Theorem 6.3 establishes the coefficient
comparison and convergence. Theorems 9.10–9.12 give the operator correspondence
and its compatibility with the geometric data. The Schwarzschild application
in §10 and Appendix K lies outside the formalization.

The [checked Lean source](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/tree/8d92c8a38f2db5cd6141265752e864a0c3c93051)
and the [blueprint](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/blob/6b07101841a7be03f8d97590f1628f92933a73bf/BLUEPRINT-9.12.md)
refer to manuscript v1.1. Version 1.2 retains the theorem and equation numbers.
It makes the hypotheses on families explicit and clarifies both inverse
comparisons. The [proof guide](release/paper-v1.2/lean/README.md) traces the
arguments and identifies which parts of the auxiliary results enter the proofs.

- [Manuscript in Markdown](release/paper-v1.2/manuscript.md) · [Standalone TeX](release/paper-v1.2/manuscript.tex) · [Bibliography](release/paper-v1.2/references.bib)
- [Revision notes](release/paper-v1.2/RELEASE-NOTES.md) · [Build and verification](BUILDING.md) · [Publication record](PUBLICATION.md)
- [Finite-readout proof note](release/paper-v1.0/PROOF.md) · [Notation](release/paper-v1.0/notation.md) from the original edition

## Computational supplement

The [SageMath and SymPy supplement](computations/README.md) provides symbolic
identity checks, finite examples and numerical observations. The
[formula index](computations/CHECKS.md) distinguishes these checks, and the
[independent implementation](computations/INDEPENDENT-EVIDENCE.md) records
seven geometric witnesses and negative controls. The computational code, inputs
and results of version 0.2.0-r3 are unchanged. Its source locations identify the
v1.0 manuscript used for those computations.

## Editions and citation

For citations, use the DOI for the edition you consulted.

| Paper | PDF | GitHub release | Version DOI | Hexagon |
|---|---|---|---|---|
| v1.2 | [PDF](release/paper-v1.2/manuscript.pdf) | [paper-v1.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.2) | [10.5281/zenodo.25309051](https://doi.org/10.5281/zenodo.25309051) | [2611.00123v3](https://hexagonmath.org/2611.00123v3) |
| v1.1 | [PDF](release/paper-v1.1/manuscript.pdf) | [paper-v1.1](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.1) | [10.5281/zenodo.24197319](https://doi.org/10.5281/zenodo.24197319) | [2611.00123v2](https://hexagonmath.org/2611.00123v2) |
| v1.0 | [PDF](release/paper-v1.0/manuscript.pdf) | [paper-v1.0](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.0) | [10.5281/zenodo.23975732](https://doi.org/10.5281/zenodo.23975732) | [2611.00123v1](https://hexagonmath.org/2611.00123v1) |

[CITATION.cff](CITATION.cff) describes paper v1.2. The [Zenodo concept DOI](https://doi.org/10.5281/zenodo.23975731)
groups the archived versions. Hexagon numbers revisions independently.

[License terms](LICENSE) cover the paper and documentation under CC BY 4.0
and the author's code under Apache 2.0.
