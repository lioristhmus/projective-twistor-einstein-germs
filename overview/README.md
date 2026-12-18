# From two twistor classes to analytic Einstein germs

Lior Isthmus · Overview v1.0 · Revised 18 December 2026

[Read the PDF](analytic-einstein-overview-v1.0.pdf) · [Markdown and MathJax source](analytic-einstein-overview-v1.0.md) · [Standalone TeX](analytic-einstein-overview-v1.0.tex) · [Bibliography](references.bib)

This overview has its own version. For the other three papers, see the [illustrated overviews](https://github.com/lioristhmus#start-with-the-illustrated-overviews).

## Reference edition

Paper 1 · [paper-v1.2](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.md) · [Original PDF](https://github.com/lioristhmus/projective-twistor-einstein-germs/blob/paper-v1.2/release/paper-v1.2/manuscript.pdf) · Proof guide on page 8

- Manuscript Git blob `0d00e988ba8d03cd9b23f34e0dced724a4abaf54`
- Manuscript SHA-256 `cc957c4dbc2c9e0a5cfa43e6fe806a407ee53f93a18e981eb3a68e0988074daa`

The three requirements on page 1 describe the local analytic formulation in Paper 1. Page 7 explains Penrose’s proposal to let the opposite chirality act through derivatives. Theorem 9.12 realizes active patching in the specified model. Comparison with every unreduced Palatial presentation remains a separate question. Page 8 distinguishes Sharma’s variational result and the Schwarzschild construction of Adamo, Araneda, Seet and Sharma from the correspondence for all marked analytic germs. The Schwarzschild citation follows the first arXiv version used in the introduction of Paper 1. For Sharma’s action, see also [Paper 4, Section 17.3](https://github.com/lioristhmus/smooth-global-twistor-sources/blob/v1.1/paper/smooth-global-twistor-sources-en-v1.1.md?plain=1#L4502-L4508). The formalization covers the specified projective operator model, including Theorems 2.4, 6.3 and 9.10–9.12. Section 10 and Appendix K are applications outside that scope.

The [Lean package](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/tree/8d92c8a38f2db5cd6141265752e864a0c3c93051) uses manuscript v1.1. This overview follows v1.2, which clarifies the family hypotheses and inverse comparisons. In `paper-v1.1-lean-9.12-v6` the final suffix identifies the revision of the Lean statement of Theorem 9.12. The printed reference gives the full release identifier. The [hypotheses](https://github.com/lioristhmus/projective-twistor-einstein-germs-lean/blob/8d92c8a38f2db5cd6141265752e864a0c3c93051/CORRESPONDENCE.md#scope-of-the-hypotheses), blueprint and theorem index are linked on page 8.

## Figures

| Figure | Editable TikZ | Vector artwork | Markdown image |
| --- | --- | --- | --- |
| 1 | [physical-sky.tex](figures/physical-sky.tex) | [PDF](figures/physical-sky.pdf) | [PNG](figures/physical-sky.png) |
| 2 | [coefficient-comparison.tex](figures/coefficient-comparison.tex) | [PDF](figures/coefficient-comparison.pdf) | [PNG](figures/coefficient-comparison.png) |

## Rebuilding the PDF

The standalone TeX file includes the typeset references and uses the vector PDFs in [figures/](figures/). To reproduce the document in a clean directory, copy the TeX file and the figures folder there. With TeX Live 2026, run the following in that directory.

~~~sh
for pass in 1 2 3; do
  SOURCE_DATE_EPOCH=1797552000 pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error analytic-einstein-overview-v1.0.tex || break
done
~~~

The Markdown source uses the PNG illustrations. Each figure also has an editable TikZ source.

## License

Lior Isthmus, 2026. This overview, its sources and its figures are licensed under [CC BY 4.0](../LICENSE-CC-BY-4.0.md).
