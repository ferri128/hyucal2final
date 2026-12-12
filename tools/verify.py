#!/usr/bin/env python3
"""Check that every math expression of the Markdown source appears in the LaTeX files
(ignoring answer boxes added by the converter) and count the structural elements."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
md = (ROOT/'source'/'Cal2finalnote_EN_KO.md').read_text(encoding='utf-8')
cut = md.index('\\newpage')
parts = {'en': md[:cut], 'ko': md[cut:]}
def norm(s):
    s = re.sub(r'\\(boxed|tboxed)\{', '{', s)
    s = s.replace('\\dfrac', '\\frac').replace('’', "'")
    return re.sub(r'\s+', '', s).replace('{', '').replace('}', '').replace('&', '')
ok = True
for lang, src in parts.items():
    tex = ''.join((ROOT/lang/f).read_text(encoding='utf-8') for f in sorted(p.name for p in (ROOT/lang).glob('*.tex')))
    T = norm(tex)
    disp = re.findall(r'\$\$(.+?)\$\$', src, re.S)
    inl = re.findall(r'(?<!\$)\$([^$\n]+?)\$(?!\$)', re.sub(r'\$\$.+?\$\$', '', src, flags=re.S))
    miss = [m for m in disp + inl if norm(m) not in T]
    # aligned displays are split line by line, so check each line separately
    miss2 = []
    for m in miss:
        rows = [r for r in re.split(r'\\\\', m) if r.strip() and 'begin{' not in r and 'end{' not in r]
        if not all(norm(r) in T for r in rows):
            miss2.append(m)
    print(lang, 'display', len(disp), 'inline', len(inl), 'missing', len(miss2))
    for m in miss2[:20]: print('   MISSING:', m[:120].replace('\n', ' '))
    ok &= not miss2
    print('   units', len(re.findall(r'\\unit\{', tex)),
          'examples', len(re.findall(r'\\begin\{example\}', tex)),
          'think', len(re.findall(r'\\begin\{thinkbox\}', tex)),
          'practice solutions', len(re.findall(r'\\practicesol\{', tex)),
          'cautions', len(re.findall(r'\\begin\{caution\}', tex)), '(md:', len(re.findall(r'^> \*\*', src, re.M)), ')')
print('ALL MATH PRESENT' if ok else 'SOME MATH MISSING')
