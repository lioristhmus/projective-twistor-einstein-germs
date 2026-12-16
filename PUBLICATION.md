# Publication record

## Paper v1.2

Lior Isthmus, *A Projective Twistor Correspondence for Local Analytic Einstein Germs*.
The manuscript is dated 16 December 2026. The [GitHub release](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.2)
contains the six downloads listed below.

[Paper](release/paper-v1.2/manuscript.pdf) · [Revision notes](release/paper-v1.2/RELEASE-NOTES.md) · [Citation](CITATION.cff) · [Build and verification](BUILDING.md)

| File | Contents |
|---|---|
| `projective-twistor-einstein-germs-v1.2.pdf` | The 226-page paper with links to the formal proofs |
| `projective-twistor-einstein-germs-v1.2-source.zip` | Paper sources, earlier editions, proof guide, computations, build scripts and licenses |
| `projective-twistor-einstein-germs-v1.2-hexagon.zip` | Standalone TeX and bibliography |
| `local-einstein-computations-0.2.0-r3.zip` | Computational supplement with an updated file check |
| `paper1-lean-9.12-v6.zip` | Checked Lean source, original verification records and updated proof guide in separate directories |
| `SHA256SUMS` | Checksums of the five downloads above |

The Lean [source](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/tree/8d92c8a38f2db5cd6141265752e864a0c3c93051)
and [guide](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/blob/6b07101841a7be03f8d97590f1628f92933a73bf/BLUEPRINT-9.12.md)
use distinct revisions. The suffix `v6` marks the sixth internal revision of the
Lean statement of Theorem 9.12. The guide points to the checked sources and to the v1.1 text
used in the formalization.

## Archived editions

- [v1.1](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.1) · [Zenodo](https://doi.org/10.5281/zenodo.24197319) · [Hexagon](https://hexagonmath.org/2611.00123v2)
- [v1.0](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.0) · [Zenodo](https://doi.org/10.5281/zenodo.23975732) · [Hexagon](https://hexagonmath.org/2611.00123v1)

The [concept DOI](https://doi.org/10.5281/zenodo.23975731) groups the Zenodo
editions. The [publication status](PUBLICATION-STATUS.json) records the identifiers
for each edition. The original tags identify the sources at first publication.

## Source packaging update · 17 December 2026

Use the [paper source ZIP](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/download/paper-v1.2/projective-twistor-einstein-germs-v1.2-source.zip)
or the [Hexagon ZIP](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/download/paper-v1.2/projective-twistor-einstein-germs-v1.2-hexagon.zip)
for the updated TeX. GitHub generates its additional source archives from the
original tag. The updated TeX uses a neutral name for an abstract formatting
error. This also applies to the bundled v1.1 copy. The supplement now checks
for home directory paths independently of the account name.

The paper PDFs, Markdown, bibliographies, Lean archive and computational
results are unchanged. The [baseline](release/paper-v1.2/BASELINE.json)
records both the original v1.1 hashes and the two updated file hashes.
The archived v1.1 release retains the original supplement.
