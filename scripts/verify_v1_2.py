#!/usr/bin/env python3
"""Verify the v1.2 publication files, labels and source history offline."""

import hashlib
import json
from pathlib import Path
import re
import sys

from prepare_release_v1_1 import fingerprint

ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = ROOT / 'release/paper-v1.1'
PAPER = ROOT / 'release/paper-v1.2'


def read(name):
    return json.loads((PAPER / name).read_text(encoding='utf-8'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if not __debug__:
        sys.exit('Run the verifier without Python optimization.')
    baseline = read('BASELINE.json')
    # Keep the tagged hashes for provenance. The bundled v1.1 TeX has
    # a new diagnostic name, so the bundled checksum record also differs.
    bundled = baseline['bundled_diagnostic_update']
    assert set(bundled) == {'release/paper-v1.1/manuscript.tex',
                            'release/paper-v1.1/SOURCE-CHECK.json'}
    assert bundled.keys() <= baseline['frozen_release_files'].keys()
    for name, original in baseline['frozen_release_files'].items():
        assert digest(ROOT / name) == bundled.get(name, original), name
    checks = read('SOURCE-CHECK.json')
    for name, expected in checks['file_sha256'].items():
        assert digest(PAPER / name) == expected, name

    ledger = read('CHANGES.json')
    assert ledger['baseline_commit'] == baseline['baseline_commit']
    assert ledger['baseline_markdown_sha256'] == digest(PREVIOUS / 'manuscript.md')
    assert ledger['markdown_sha256'] == digest(PAPER / 'manuscript.md')
    assert ledger['baseline_bibliography_sha256'] == digest(PREVIOUS / 'references.bib')
    assert ledger['bibliography_sha256'] == digest(PAPER / 'references.bib')
    old = (PREVIOUS / 'manuscript.md').read_text(encoding='utf-8')
    new = (PAPER / 'manuscript.md').read_text(encoding='utf-8')
    lines = old.splitlines(keepends=True)
    revised = new.splitlines(keepends=True)
    for edit in reversed(ledger['changes']):
        start = edit['v11_start_line'] - 1
        stop = edit['v11_stop_line_exclusive'] - 1
        assert ''.join(lines[start:stop]) == edit['before'], start
        left = edit['v12_start_line'] - 1
        right = edit['v12_stop_line_exclusive'] - 1
        assert ''.join(revised[left:right]) == edit['after'], left
        lines[start:stop] = edit['after'].splitlines(keepends=True)
    assert ''.join(lines) == new, 'Revision history did not reproduce v1.2'
    old_bib = (PREVIOUS / 'references.bib').read_text(encoding='utf-8')
    new_bib = (PAPER / 'references.bib').read_text(encoding='utf-8')
    assert old_bib + ledger['added_bibliography_entry'] == new_bib
    assert len(re.findall(r'^@\w+\{', new_bib, re.M)) == 26

    tex = (PAPER / 'manuscript.tex').read_text(encoding='utf-8')
    previous = (PREVIOUS / 'manuscript.tex').read_text(encoding='utf-8')
    header = (ROOT / 'common/styles/ams-abstract-heading.tex').read_text()
    for source in (header, previous, tex):
        assert re.findall(r'\\PackageError\{([^}]+-ams-abstract)\}', source) == ['paper-ams-abstract']
    labels = re.findall(r'\\label\{([^}]+)\}', tex)
    assert labels == re.findall(r'\\label\{([^}]+)\}', previous)
    assert len(labels) == len(set(labels)) == 875
    equations = [key for key in labels if key.startswith('eq:')]
    assert len(equations) == 499
    refs = re.findall(r'\\ref\{(eq:[^}]+)\}', tex)
    assert len(refs) == 149 and set(refs) <= set(equations)
    layout = read('V12-ADJUSTMENTS.json')
    assert layout['output_sha256'] == digest(PAPER / 'manuscript.tex')
    regions = fingerprint(tex)
    assert len(regions) == layout['math_regions'] == 5917
    assert hashlib.sha256(json.dumps(regions).encode()).hexdigest() == layout['math_fingerprint']

    # Markdown uses both a blank line and a space after a topic title.
    # Both must produce a separate title line in the typeset paper.
    heads = re.findall(r'^\*\*([^*\n]+)\.\*\*', new, re.M)
    topics = [h for h in heads if not re.match(
        r'^(?:Theorem|Corollary|Proposition|Definition|Example|Lemma) (?:[A-L]|\d+)\.\d+', h)]
    assert len(topics) == 24 and topics.count('Metric and Cauchy switches') == 1
    topics.remove('Metric and Cauchy switches')  # Already printed in Lemma K.21.
    printed = re.findall(r'^\\papertopic\{(?:\\protect\\phantomsection\\label\{[^}]+\})*([^{}]+)\}$', tex, re.M)
    assert topics == printed and len(set(printed)) == 23
    assert tex.count('Metric and Cauchy switches') == 1

    # Check the literal items in the file supplied to a TeX indexer.
    assert tex.count(r'\section*{References}') == 1
    assert r'\begin{CSLReferences}' not in tex and r'\end{CSLReferences}' not in tex
    _, listing = tex.split('\\begin{thebibliography}{}\n\\raggedright\\interlinepenalty=10000\\relax')
    listing, _ = listing.split(r'\end{thebibliography}')
    assert hashlib.sha256(listing.encode()).hexdigest() == layout['bibliography_sha256']
    parts = re.split(r'^\\bibitem\[\]\{ref-([^{}]+)\}\n', listing, flags=re.M)
    keys = parts[1::2]
    assert not parts[0].strip() and all(entry.strip() for entry in parts[2::2])
    assert keys == layout['bibliography_keys']
    assert len(keys) == len(set(keys)) == tex.count(r'\bibitem') == 26
    bib_keys = re.findall(r'^@\w+\{([^,]+),', (PAPER / 'references.bib').read_text(), re.M)
    citations = re.findall(r'(?<![\w.])@(?!eq:)([A-Za-z][\w.-]*)', new)
    assert len(bib_keys) == 26 and len(citations) == 60
    assert set(keys) == set(bib_keys) == set(citations)

    links = read('LEAN-LINKS.json')
    assert links['source'] == links['repository'] + '/tree/' + ledger['lean_commit']
    assert all(link.startswith('https://') and link in tex for link in links.values())
    for path in ('lean/BLUEPRINT-9.12.md', 'lean/blueprint/manuscript.md'):
        assert '](' + path + ')' in new and (PAPER / path).is_file()
    assert not re.search(r'\\href\{(?:lean/|file:|/)', tex)
    print(json.dumps({
        'status': 'PASS', 'version': '1.2',
        'replayed_manuscript_edits': len(ledger['changes']),
        'previous_release_files': len(baseline['frozen_release_files']),
        'bibliography_entries': len(keys), 'citation_occurrences': len(citations),
        'bibliography_environment': 'thebibliography',
        'ordered_TeX_labels_unchanged': len(labels),
        'math_regions_checked': len(regions), 'displayed_topics': len(printed),
        'numbered_equations': len(equations), 'equation_references': len(refs),
        'pinned_lean_commit': ledger['lean_commit'],
        'mathematical_jobs_executed': 0,
    }, indent=2))


if __name__ == '__main__':
    main()
