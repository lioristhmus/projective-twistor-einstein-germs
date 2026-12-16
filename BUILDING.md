# Building and verifying paper v1.2

Use Python 3.10 or later. The [standalone TeX](release/paper-v1.2/manuscript.tex)
includes the bibliography. It compiles with pdfLaTeX and standard TeX Live
packages, including `amsart`, `needspace`, `longtable` and `hyperref`.
The Markdown build also uses Bash, Pandoc and pandoc-crossref. See the
[recorded tool versions](release/paper-v1.2/BUILD-REPORT.json).

## Check a downloaded copy

Run from the root of the extracted source archive or Git checkout.

```sh
python3 -B scripts/verify_release.py
shasum -a 256 -c SHA256SUMS
```

The Python verifier uses the standard library. It checks the file inventory,
the earlier editions, the computational supplement's recorded evidence,
the v1.1 to v1.2 source edits, labels, math fingerprints and links.
The standalone TeX embeds 26 entries in `thebibliography`. The check compares
their keys with the Markdown citations and BibTeX records and verifies the order
and content of the exported entries. External indexing is a separate step.
Run without Python optimization so that assertions are active. The root checksum
file covers repository files. The checksum file accompanying the release
downloads covers the five distribution files.

## Typeset the paper

```sh
python3 -B scripts/build_paper.py --from-tex
python3 -B scripts/build_paper.py
```

The first command compiles the standalone TeX. The second regenerates TeX
from [Markdown](release/paper-v1.2/manuscript.md) and
[the bibliography](release/paper-v1.2/references.bib). Both write to
`build/paper-v1.2/`. Intermediate files go to `tmp/`. To compare the two
outputs, save the first before running the second.

The Markdown export replaces the two bundled guide links with
[pinned HTTPS links](release/paper-v1.2/LEAN-LINKS.json) in a temporary copy.
The v1.1 layout pass preserves the original labels. The v1.2 pass formats
headings, hyperlinks, tables and the bibliography. It checks mathematical
regions before and after the adjustments. The driver repeats pdfLaTeX until
the contents and cross-references stabilize. The preliminary export can
report an overfull line before the equation and heading passes. Check the
final log in `build/paper-v1.2/manuscript.log` for the adjusted document.
Different versions of Pandoc
may generate different TeX. The layout passes stop if expected text changes.
Use the standalone TeX for the shortest reproduction path. PDF timestamps
and file identifiers may differ even when the pages render identically.

## Earlier editions and companion checks

```sh
python3 -B scripts/build_paper.py --version 1.1 --from-tex
python3 -B scripts/build_paper.py --version 1.0 --from-tex
```

The v1.0 command uses XeLaTeX. Its original Markdown workflow is available
at tag `paper-v1.0`. The v1.1 Markdown workflow is available with `--version 1.1`.

The above checks and builds do not run Lean or the computational experiments.
See the [Lean source instructions](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/tree/8d92c8a38f2db5cd6141265752e864a0c3c93051)
and the [computational supplement](computations/README.md) to reproduce those
separate results.
