# Calculus II — Final Exam Review (English & Korean Edition)

Source of `Calculus_II_Final_Review.pdf`: multiple integrals and vector calculus,
Sections 12.3, 12.5–12.7 and 13.1–13.9. Part I is in English and Part II in Korean;
the two parts have the same mathematics and the same numbering.

## Compile

Requirements: TeX Live 2022 or newer with XeLaTeX, the `kotex` (xetexko) bundle,
TikZ/PGFPlots, tcolorbox, and these fonts:

| Role | Font |
|---|---|
| Latin text | STIX Two Text (`STIXTwoText-*.otf`, in TeX Live's `stix2-otf`) |
| Math | STIX Two Math (`STIXTwoMath-Regular.otf`) |
| Headings | Fira Sans (`FiraSans-*.otf`, in TeX Live's `fira`) |
| Korean | Noto Serif CJK KR, Noto Sans CJK KR (system fonts) |

```bash
latexmk -xelatex main.tex
```

or, without latexmk, run XeLaTeX three times (the table of contents, page
references and PDF bookmarks need the extra passes):

```bash
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

All fonts are embedded in the resulting PDF.

## Layout of the source

| Path | Contents |
|---|---|
| `main.tex` | Master file: cover, Part I (English), Part II (Korean) |
| `cal2style.sty` | All layout: page geometry, fonts, colours, headings, running heads, boxes (definition, theorem, key formula, example, caution, think further), TOC, TikZ styles |
| `cover.tex` | Cover page |
| `en/`, `ko/` | One file per unit (`unit01.tex` … `unit13.tex`), the method guide (`front-method.tex`), practice problems (`unit14-practice.tex`) and the review appendices A–C (`review-a-formulas.tex`, `review-b-guide.tex`, `review-c-mistakes.tex`) |
| `figures/` | 19 TikZ/PGFPlots figures, shared by both languages (captions live in the unit files) |
| `source/Cal2finalnote_EN_KO.md` | The original notes |
| `tools/md2tex.py` | Converts the notes into `en/unit*.tex`, `ko/unit*.tex`, `*/front-method.tex` and `*/unit14-practice.tex` |
| `tools/verify.py` | Checks that every math expression of the notes appears in the LaTeX, and counts units, examples, Think Further boxes and practice solutions |
| `tools/gen_contours.py` | Generates `figures/fig-gradient-contours.tex` (exact level curves) |
| `tools/build_figs.sh` | Builds each figure on its own page in `build/figs/` for previewing |

## Regenerating the unit files

The unit files are generated; edit the notes or the converter, not the output:

```bash
python3 tools/md2tex.py
```

```bash
python3 tools/verify.py
```

The converter copies all mathematics verbatim and only adds structure.
Every hand edit (boxed final answers that are not the last display, two wording
fixes in the Korean text) is listed in `OVERRIDES` in `tools/md2tex.py`.
The appendices A–C and the cover are written by hand and are not generated.
