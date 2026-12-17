# Publication record

## Paper v1.2

Lior Isthmus, *A Projective Twistor Correspondence for Local Analytic Einstein Germs*.
The manuscript is dated 16 December 2026. The [GitHub release](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/tag/paper-v1.2)
and [Zenodo record 25309051](https://zenodo.org/records/25309051) provide the same six downloads.
Cite v1.2 using [DOI 10.5281/zenodo.25309051](https://doi.org/10.5281/zenodo.25309051).
[Hexagon 2611.00123v3](https://hexagonmath.org/2611.00123v3) is the third public version of this paper on Hexagon.
Its PDF adds the Hexagon identifier in the left margin of the first page. Its source ZIP
contains the same two files as the Hexagon upload below, with different compression.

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
for each edition.

## Source packaging update · 17 December 2026

The `paper-v1.2` tag moved from `5c42bf1`
to [a6ced6e](https://github.com/lioristhmus/projective-twistor-einstein-germs/commit/a6ced6e607c8ca23c4c58730461b5b7736d6a2ac).
The GitHub source ZIP and tar.gz now contain the same 158 files as the
[paper source ZIP](https://github.com/lioristhmus/projective-twistor-einstein-germs/releases/download/paper-v1.2/projective-twistor-einstein-germs-v1.2-source.zip).
The publication records inside those archives describe the package before
the tag moved. The records on `main` include the later deposits.

The revised TeX uses a neutral label for an abstract formatting error, including
in the bundled copy of v1.1. The supplement checks for home directory paths
independently of the account name.

The paper PDFs, Markdown, bibliographies, Lean archive and computational
results are unchanged. The [baseline](release/paper-v1.2/BASELINE.json)
records both the original v1.1 hashes and the two updated file hashes.
The archived v1.1 release retains the original supplement.
