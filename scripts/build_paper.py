#!/usr/bin/env python3
"""Build a paper copy without overwriting any fixed release."""
import argparse
import json
import re
from pathlib import Path
import shutil
import sys
import subprocess
ROOT = Path(__file__).resolve().parents[1]
def main():
    if not __debug__:
        sys.exit("Run without Python optimization to enable source checks.")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', choices=('1.0', '1.1', '1.2'), default='1.2')
    p.add_argument('--from-tex', action='store_true')
    args = p.parse_args()
    paper = ROOT / ('release/paper-v' + args.version)
    out = ROOT / ('build/paper-v' + args.version)
    out.mkdir(parents=True, exist_ok=True)
    from_tex = args.from_tex or args.version == '1.0'
    if from_tex:
        shutil.copyfile(paper / 'manuscript.tex', out / 'manuscript.tex')
    else:
        source = paper
        if args.version == '1.2':
            source = out / 'input'
            source.mkdir(exist_ok=True)
            shutil.copyfile(paper / 'references.bib', source / 'references.bib')
            links = json.loads((paper / 'LEAN-LINKS.json').read_text())
            text = (paper / 'manuscript.md').read_text()
            for key, path in [('blueprint', 'lean/BLUEPRINT-9.12.md'),
                              ('index', 'lean/blueprint/manuscript.md')]:
                original = '](' + path + ')'
                if text.count(original) != 1:
                    raise ValueError('Expected one reference to ' + path)
                text = text.replace(original, '](' + links[key] + ')')
            (source / 'manuscript.md').write_text(text)
        if args.version == '1.2':
            print('Preliminary export. The heading, equation and table passes follow.', flush=True)
        subprocess.run(['bash', str(ROOT / 'scripts/export_markdown.sh'),
                        '--profile', 'standard', '--keep-work', '--output-dir', str(out),
                        '--output-stem', 'manuscript', str(source / 'manuscript.md')],
                       cwd=source, check=True, timeout=900)
        passes = ['prepare_release_v1_1.py']
        if args.version == '1.2':
            passes.append('prepare_release_v1_2.py')
        for step in passes:
            subprocess.run([sys.executable, '-B', str(ROOT / 'scripts' / step),
                            str(out / 'manuscript.tex')], check=True, timeout=60)
    engine = 'xelatex' if args.version == '1.0' else 'pdflatex'
    last = None
    for i in range(1, 5):
        result = subprocess.run([engine, '-no-shell-escape', '-halt-on-error',
                                 '-interaction=nonstopmode', 'manuscript.tex'],
                                cwd=out, capture_output=True, timeout=180)
        (out / f'latex-final-{i}.log').write_bytes(result.stdout + result.stderr)
        result.check_returncode()
        if args.version != '1.2':
            if i == 3:
                break
            continue
        refs = [(out / ('manuscript.' + ext)).read_bytes() for ext in ('aux','toc')]
        if i >= 3 and refs == last:
            break
        last = refs
    else:
        raise RuntimeError('Cross-references have not stabilized')
    if args.version == '1.2':
        log = (out / 'manuscript.log').read_text(errors='replace')
        if re.search(r'Overfull|Missing character|undefined (?:references|citations)|'
                     r'multiply defined|destination with the same identifier|'
                     r'has been referenced but does not exist', log, re.I):
            raise RuntimeError('Inspect ' + str(out / 'manuscript.log'))
        print('Final v1.2 layout and cross-references checked after adjustments.')
    print(out / 'manuscript.pdf')
if __name__ == '__main__':
    main()
