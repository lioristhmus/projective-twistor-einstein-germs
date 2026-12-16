#!/usr/bin/env python3
"""Postprocess the v1.2 paper after the v1.1 label, table and formula pass."""
from pathlib import Path
from hashlib import sha256
import json
import re
import sys

from prepare_release_v1_1 import fingerprint

root=Path(__file__).resolve().parents[1]
target=Path(sys.argv[1])
old=root/'release'/'paper-v1.1'
urls=json.loads((root/'release'/'paper-v1.2'/'LEAN-LINKS.json').read_text())
base=target.read_text()
tex=base
tasks=[]
def once(old,new,label):
    global tex
    assert tex.count(old)==1,(label,tex.count(old))
    tex=tex.replace(old,new,1)
    tasks.append(label)
def link(key,label): return r'\href{'+urls[key]+'}{'+label+'}'
once(r'  pdflang={en},', '  pdfsubject={Manuscript v1.2, 16 December 2026},\n  pdflang={en},','Identify the manuscript revision in PDF metadata')
contact=r'\footnotetext[1]{Email: \href{mailto:lioristhmus@proton.me}{\nolinkurl{lioristhmus@proton.me}}}'
sep=r'\enspace\textperiodcentered\enspace '
extra=sep+link('repository','Lean repository')+sep+link('blueprint','Proof blueprint')
once(contact,contact[:-1]+extra+'}','Provide both links in the existing first-page contact line')
once(r'\texttt{BLUEPRINT-9.12.md}',link('blueprint',r'\texttt{BLUEPRINT-9.12.md}'),'Make the blueprint filename a direct link as well')
once(r'\texttt{8d92c8a38f2d}',link('source',r'\texttt{8d92c8a38f2d}'),'Link the printed source revision to the checked tree')
once('Gravitational Googly Problem}. Version 6.',r'''Gravitational Googly Problem}. Lean 4 formalization through Theorem 9.12
(statement revision \texttt{v6}), based on manuscript v1.1. Accompanying
'''+link('blueprint','proof blueprint')+' and '+link('index','index by theorem number')+'.','Render the Lean bibliography note and distinguish its statement revision from a release number')
start=tex.index(r'\label{eq:gg-ordinary-section-scale-invariance}')
eq=tex[start:tex.index(r'\end{equation}',start)]
assert eq.count(r'\qquad')==2
once(eq,eq.replace(r'\qquad',r'\quad'),'Keep the three identities in Eq. (75) within the text width by tightening horizontal spaces')
assert fingerprint(base)==fingerprint(tex)
labels=lambda s:re.findall(r'\\label\{([^}]+)\}',s)
oldtex=(old/'manuscript.tex').read_text()
assert labels(tex)==labels(base)==labels(oldtex)
assert len(labels(tex))==875 and len(set(labels(tex)))==875
assert not re.search(r'/[U]sers/|/private/|localhost|\\href\{lean/|file:|127\.0\.0\.1',tex)
assert tex.count(r'\tableofcontents')==1
logs={'events':tasks,'input_sha256':sha256(base.encode()).hexdigest(),
      'math_regions':len(fingerprint(tex)),'labels':len(labels(tex)),
      'math_fingerprint':sha256(json.dumps(fingerprint(tex)).encode()).hexdigest()}
src=tex
s=src
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b,1)
replace(r'\usepackage{bookmark}',r'''\usepackage{needspace}
\usepackage{bookmark}
% A discretionary line ending for the printed heading only.
\makeatletter
\newcommand{\paperheadbreak}{\ifx\protect\@typeset@protect\newline\else\space\fi}
\makeatother
\pdfstringdefDisableCommands{\def\paperheadbreak{ }}''')
for a,b in [
 ('Finite witnesses and polynomial curvature\ncompletion','Finite witnesses and'+r'\paperheadbreak polynomial curvature completion'),
 ('The coefficient estimate for the original record\nderivations','The coefficient estimate for'+r'\paperheadbreak the original record derivations'),
 ('The intrinsic projective optical bundle and its\nobstruction','The intrinsic projective'+r'\paperheadbreak optical bundle and its obstruction'),
 ('A fixed representative inverse for the curved\nPenrose\ntransform','A fixed representative inverse'+r'\paperheadbreak for the curved Penrose transform'),
 ('Finite Schwarzschild comparisons and screen\ntransport','Finite Schwarzschild comparisons'+r'\paperheadbreak and screen transport')]:
 replace(a,b)
logs['events'].append('Balance the appendix A, B, D, E and K headings without splitting words. Preserve the original bookmark and contents text.')
def protect(key,n):
 item=r'\protect\phantomsection\label{'+key+'}'
 replace(item,r'\Needspace{'+str(n)+r'\baselineskip}'+'\n'+item)
s,aliases=re.subn(r'(\\pandocstatementheading\{\\protect\\phantomsection\\label\{[^}]+\})\n\n(?=\\protect\\phantomsection\\label)',r'\1',s)
assert aliases==4
# Each structural title is a display. The number of a proposition belongs
# with its own text, even when it opens a subsection with a different number.
a=s.index("% Match amsart's theorem preskip")
b=s.index('% House style for standard',a)
style=r'''% Manuscript hierarchy. Retain the original numbering, contents and outline.
\raggedbottom
\makeatletter
\renewcommand{\subsection}{\@startsection{subsection}{2}\z@
  {-.98\linespacing}{.53\linespacing}{\normalfont\bfseries\raggedright\hyphenpenalty\@M}}
\renewcommand{\subsubsection}{\@startsection{subsubsection}{3}\z@
  {-.76\linespacing}{.35\linespacing}{\normalfont\itshape\raggedright\hyphenpenalty\@M}}
\renewcommand{\paragraph}{\@startsection{paragraph}{4}\z@
  {-.64\linespacing}{.28\linespacing}{\normalfont\raggedright\hyphenpenalty\@M}}
\newcommand{\papertopic}[1]{%
  \par\addpenalty{\@secpenalty}\addvspace{.64\baselineskip}%
  {\normalfont\bfseries\noindent #1\par}%
  \nobreak\vskip .22\baselineskip\@afterindentfalse\@afterheading
}
\newcommand{\pandocstatementheading}[1]{%
  \par\if@nobreak\else
    \addpenalty{\@beginparpenalty}\addvspace{.55\baselineskip}%
  \fi
  \noindent{\normalfont\bfseries #1}\hskip.5em\relax\ignorespaces
}
\makeatother
'''
s=s[:a]+style+s[b:]
stmt=r'(\\pandocstatementheading\{(?:\s*\\protect\\phantomsection\\label\{[^}]+\})*\s*[^{}]+?\})\s*\n\n'
s,n=re.subn(stmt,r'\1\n',s)
assert n==113,n
logs['events'].append('Use display headings at all three levels. Set the 113 statement labels with their own text. Suppress extra vertical glue for adjacent heads.')
# Keep the source and generated destinations on the same page as the heading.
pat=r'((?:\\protect\\phantomsection\\label\{[^}]+\}\s*)+)\\(subsection|subsubsection|paragraph)\{(.*?)\}\\label\{[^}]+\}\s*'
heads=list(re.finditer(pat,s,re.S))
assert len(heads)==119,len(heads)
for i,m in enumerate(heads):
 if i and heads[i-1].end()==m.start():continue
 key=re.search(r'\\label\{([^}]+)\}',m[1])[1]
 j=i
 while j+1<len(heads) and heads[j].end()==heads[j+1].start():j+=1
 n=(5.4 if m[2]=='subsection' else 4.2)+1.4*(j-i)
 if m[3].startswith('L.'):n=13
 if '\\paperheadbreak' in m[3]:n+=1
 if s.startswith('\\pandocstatementheading',heads[j].end()):n+=.8
 specials={
           'sec:sh-integrated-comparison':8,'sec:sh-optics-5':9}
 protect(key,specials.get(key,round(n,1)))
logs['events'].append('Reserve space before section anchors for the opening text. Keep adjoining titles together and put page slack at the foot.')
replace('Uniqueness of the calibrated scale on this\nSchwarzschild\nneighborhood',
        r'Uniqueness of the calibrated scale\paperheadbreak on this Schwarzschild neighborhood')
# Keep the contents as one navigable list. The abstract and contact stay together.
replace(r'\tableofcontents',r'''\clearpage
\begingroup
\small
\makeatletter
\def\contentsnamefont{\normalsize\scshape}
\def\@pnumwidth{2.45em}
\def\l@section{\@tocline{1}{.09\baselineskip}{0pt}{1.4em}{}}
\def\l@subsection{\@tocline{2}{.09\baselineskip}{0pt}{1.4em}{}}
\makeatother
\tableofcontents
\endgroup''')
logs['events'].append('Keep the 24 contents entries together, aligned on page two. Balance the long title of K.1.7.')
# The two identical headings at K.21 have two anchors but one printed name.
outer=r'\protect\phantomsection\label{sec:fro-b-switches}'
inner=r'\protect\phantomsection\label{lem:fro-b-cauchy-switch}'
name='Metric and Cauchy switches'
lemma=r'\pandocstatementheading{'+inner+'Lemma K.21 ('+name+').}'
replace(outer+'\n\n'+r'\textbf{'+name+'.}\n\n'+lemma,lemma.replace(inner,outer+inner))
logs['events'].append('At Lemma K.21 print the identical heading and lemma caption once, with both destinations in their original order.')
# Notes on statements use the text weight, as in AMS theorem heads.
s,n=re.subn(r'(\\pandocstatementheading\{(?:\s*\\protect\\phantomsection\\label\{[^}]+\})*\s*\w+ [A-L0-9]+\.\d+) \(',
            lambda m:m[1]+r' \mdseries\small (',s)
assert n==16,n
# The statement pass has already handled numbered results. All remaining
# topic heads introduce units of text, even when Markdown starts the next
# sentence on the same line. Suppress their final stop in display style.
top=r'^(?P<anchors>(?:\\protect\\phantomsection\\label\{[^}]+\}\s*)*)\\textbf\{(?P<title>[^{}]+)\.\}\s+'
def topic(m):
 return r'\papertopic{'+m['anchors'].replace('\n','')+m['title']+'}\n'
s,n=re.subn(top,topic,s,flags=re.M)
assert n==23 and s.count(r'\papertopic{')==23,n
logs['events'].append('Set the 16 parenthetical statement titles at regular weight, one size smaller. Display all 23 unnumbered topics without a final period, keeping them with the text they introduce.')
# Keep Pandoc's hanging indent and entry spacing, but expose the actual
# bibliography and each keyed entry to readers of the standalone TeX.
# The text already contains the full author-year citations in this edition.
body, entries = s.split(r'\begin{CSLReferences}{1}{1}' + '\n' + r'\sloppy')
entries, tail = entries.split(r'\end{CSLReferences}')
assert not re.search(r'\\(?:citeproc|cite|nocite)\b', body.split(r'\begin{document}')[1])
item = r'\bibitem[\citeproctext]{ref-'
keys = re.findall(re.escape(item) + r'([^{}]+)\}', entries)
assert len(keys) == len(set(keys)) == entries.count(r'\bibitem') == 26
opening = r'''\begingroup\small
\renewenvironment{thebibliography}[1]{\CSLReferences{1}{.54}}{\endCSLReferences}
\begin{thebibliography}{}
\raggedright\interlinepenalty=10000\relax'''
marked = entries.replace(item, r'\bibitem[]{ref-')
assert marked.replace(r'\bibitem[]{ref-', item) == entries
s = body + opening + marked + r'\end{thebibliography}' + '\n' + r'\endgroup' + tail
logs['events'].append('Keep the author-year text, order, links and hanging indent. Use a standard thebibliography with one unnumbered bibitem per reference.')
logs['bibliography_keys'] = keys
logs['bibliography_sha256'] = sha256(marked.encode()).hexdigest()
# Bind both names to the actual heading rather than a separate PDF target above
# it. This also keeps external TeX environments safe when their line breaks vary.
def bind_head(m):
 keys=re.findall(r'\\label\{[^}]+\}',m[1])
 return m[2]+''.join(keys)+m[3]
s,n=re.subn(r'((?:\\protect\\phantomsection\\label\{[^}]+\}\s*)+)(\\(?:sub(?:sub)?section|paragraph)\{[^{}]+\})(\\label\{[^}]+\})',bind_head,s)
assert n==119,n
logs['events'].append('Use the typeset title itself for both the manuscript and generated anchor. Preserve all label names and their order.')
ai=r'\papertopic{\protect\phantomsection\label{sec:gg-ai-use-disclosure}'
replace(ai,r'\Needspace{10\baselineskip}'+'\n'+ai)
# Avoid splitting the word "geometry" across the page boundary above
# the two resource headings. Keep the end of the preceding sentence intact.
replace('no premise for them.', 'no premise~for~them.')
replace('The subject is local\nanalytic geometry:',r'The subject is local analytic \mbox{geometry}:')
logs['events'].append('Reflow the two paragraphs above the Lean and supplement headings without changing type size, page area or table dimensions.')
replace(r'Jacobi equations retain the affine clock \(t\).',
        r'Jacobi equations retain the affine clock~\(t\).')
logs['events'].append('Keep the affine clock variable with its noun at the end of the introduction to Theorem K.18.')
# Keep the short introductions before topic heads readable. A discretionary
# right margin applies only to the two single-sentence proof introductions.
replace(r'project nontrivially to \(M\).', r'project nontrivially~to~\(M\).')
for intro, tail in [
    ('We give the parent-domain construction', 'before the overlap\nidentities.'),
    ('We give the normalization, quotient map', 'and phase\ncalculation explicitly.')]:
 lead=r'\emph{Proof.} '+intro+' '
 replace(lead+tail, r'{\rightskip=0pt plus 1fil\relax '+lead+r'\mbox{'+tail.replace('\n',' ')+r'}\par}')
replace('the completed native comparison and\ninverse are\n',
        'the completed native comparison and\ninverse~are\n')
replace('Cauchy evolution is defined explicitly below.',
        'Cauchy evolution is defined explicitly~below.')
replace('intervals and exact terminal times.',
        r'intervals and exact \mbox{terminal times.}')
logs['events'].append('Keep short phrases together above Definition 2.2, four Appendix K topics and Eq. (449).')
# Avoid a hyphenated last word in the longest theorem note.
replace('Forward observations and conditional inverse\nobservations).}',
        'Forward observations and conditional inverse \\mbox{observations}).}')
# Use a single interword space before "Let" in a tight paragraph.
replace('We next verify compatibility with the finite computation. Let',
        r'We next verify compatibility with the finite computation.\ Let')
start=s.index(r'Write \(\Gamma=\tfrac12g^{-1}A(Dg)\), where')
para=s[start:s.index('\n\n',start)]
replace(para,r'{\rightskip=0pt plus .5em '+para+r'\par}')
logs['events'].append('Keep the last noun phrase of K.25 together. Limit excessive interword spacing in two formula-heavy paragraphs of Appendix K.')
# A table needs its column labels and first data row on the opener.
k=s.index(r'\subsubsection{L.1.')
assert s[k:].count(r'{\def\LTcaptype{none}')==5
s=s[:k]+s[k:].replace(r'{\def\LTcaptype{none}',r'{\small\setlength{\LTpre}{.26\baselineskip}\def\LTcaptype{none}')
logs['events'].append('Keep each notation heading with the column headers and first data row. Match the text size of Appendix B and use a compact gap above the five notation tables.')
def table(lead,ratios,space):
 a=s.index(lead); b=s.index(r'\end{longtable}',a)+len(r'\end{longtable}')
 old=s[a:b]
 assert old.count(r'\begin{longtable}')==1
 new=r'\Needspace{'+str(space)+r'\baselineskip}'+'\n'+old
 new=new.replace(r'{\def\LTcaptype',r'{\small\setlength{\LTpre}{.48\baselineskip}\setlength{\LTpost}{.6\baselineskip}'+'\n'+r'\def\LTcaptype')
 if ratios:
  assert sum(ratios)==100
  it=iter(ratios)
  new,n=re.subn(r'\\real\{0\.\d+\}',lambda m:r'\real{%.4f}'%(next(it)/100),new)
  assert n==len(ratios)
  new=new.replace(r'{\small',r'{\small\setlength{\tabcolsep}{3.6pt}\renewcommand{\arraystretch}{1.06}')
 replace(old,new)
table('The following list accounts for all alternating tensors in a composition',[41,15,15,17,12],10.7)
table('To obtain the inverse-order gain, choose a lower spin factor',[13,17,16,32,22],15)
table('The outer block may have either sign in the chosen factor.',[],8)
logs['events'].append('Set widths by content in the two five-column tables of Appendix B and reserve room for the table introductions and rows.')
assert s.count('→')==1
replace(r'  \newunicodechar{→}{\ensuremath{\rightarrow}}'+'\n','')
logs['events'].append('Use the existing inputenc mapping for the unused Unicode right arrow instead of redeclaring it in the preamble.')
assert fingerprint(src)==fingerprint(s)
labels=lambda x:re.findall(r'\\label\{([^}]+)\}',x)
assert labels(src)==labels(s)
logs['output_sha256']=sha256(s.encode()).hexdigest()
target.write_text(s)
(target.parent/'V12-ADJUSTMENTS.json').write_text(json.dumps(logs,indent=2)+'\n')
