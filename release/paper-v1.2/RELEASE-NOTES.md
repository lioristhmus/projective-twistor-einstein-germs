# Paper v1.2 · 16 December 2026

The [paper](manuscript.pdf) now connects the solution of the local analytic
gravitational googly problem with its [Lean 4 formalization](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean)
and [proof blueprint](lean/BLUEPRINT-9.12.md). The verified Lean revision
`8d92c8a38f2d` and the [theorem index](lean/blueprint/manuscript.md) use
[paper v1.1](../paper-v1.1/manuscript.md) as their reference text.

## Reading the revision

- Theorems 2.4 and 6.3 distinguish the return to the original classes from
  comparison of the geometric presentations on a common restriction. The
  convergence argument identifies the representatives and common radii.
- Sections 7–8 and Appendices E and H specify common neighborhoods for
  families, the optical data supplied on the independent domain and the
  comparisons needed to recover the operators.
- For independently supplied families of presentations, [Proposition 8.1](manuscript.md?plain=1#L1531-L1537)
  makes explicit that the contact forms in incidence charts meeting the
  marked sky must be jointly holomorphic in the parameters and chart variables.
- Theorems 9.10–9.12 and Appendix J track the same choices of data through
  the comparisons. Proposition J.7 explains the antilinear Lorentz comparison
  and its square.
- Section 10 and Appendix K contain the Schwarzschild application. The
  [computational supplement](../../computations/README.md) remains at
  0.2.0-r3 with its original inputs and versioned locators.

The abstract, introduction, bibliography and AI-use disclosure have been
updated. The [change ledger](CHANGES.json) records the manuscript edits and
the additional bibliography entry. The theorem and equation numbers are
preserved. Pagination has changed.
The standalone TeX marks each of the 26 references with a unique `\bibitem`
inside `thebibliography` for automatic indexing.

## Reading the PDF

The first page links directly to the Lean repository and blueprint. The
contents fit on page 2. Each section title occupies its own line or lines.
The bold statement number introduces the assertion. For example, subsection
J.6 contains Proposition J.7. These numbers refer to different sequences.

[Build report](BUILD-REPORT.json) · [Layout adjustments](V12-ADJUSTMENTS.json) · [Verification instructions](../../BUILDING.md)
