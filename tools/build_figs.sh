#!/bin/bash
# Preview every figure on its own page (useful when editing a figure).
#   bash tools/build_figs.sh            -> build/figs/<name>.pdf
# Figures use the colours and TikZ styles of cal2style.sty.
set -e
cd "$(dirname "$0")/.."
B=build/figs; mkdir -p "$B"
for f in figures/fig-*.tex; do
  n=$(basename "$f" .tex)
  cat > "$B/$n.tex" <<TEX
\documentclass[11pt,a4paper]{book}
\usepackage{cal2style}
\pagestyle{empty}
\begin{document}
\begin{center}\input{$f}\end{center}
\end{document}
TEX
done
ls "$B"/*.tex | xargs -P 4 -I{} sh -c 'n=$(basename {} .tex); TEXINPUTS=.: xelatex -interaction=nonstopmode -halt-on-error -output-directory=build/figs {} >/dev/null 2>&1 && echo "ok   $n" || echo "FAIL $n"'
