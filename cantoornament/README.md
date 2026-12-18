# cantoornament

Cantonese ornaments for any LaTeX document, in the spirit of
[pgfornament](https://ctan.org/pkg/pgfornament).

Every motif is a geometric mock of a Cantonese form: banyan, kapok,
bauhinia, lotus, chrysanthemum, lychee, Manchu-window lattice, key-fret,
wok-ear gable, Pearl River waves, a junk sail, a cash coin, an abacus.
They are drawn from circles, arcs, triangles, regular polygons, and
straight segments. There are no traced silhouettes and no imported pictures.

The package needs only `tikz` and `xcolor`. It does not depend on
`pgfornament`.

This work is distributed under the [LPPL 1.3c](LICENSE).

## Install

Put `tex/` on the TeX search path, or copy `tex/cantoornament.sty` and the
`cantoornament-*.tex` files next to your document.

```latex
\usepackage{cantoornament}
\cantoornament[width=2cm]{1}          % numbered
\cantoornament[width=2cm]{kapok}      % named
\cantoframe[corner=2, edge=11, width=8cm, height=4cm]{Text}
\cantodivider{20}
\cantofleuron{41}
```

From this directory:

```shell
TEXINPUTS=cantoornament/tex//: pdflatex your-file.tex
```

## Keys

| Key | Meaning |
|-----|---------|
| `width`, `height` | Scale the natural box |
| `color`, `accent` | Main ink and second colour |
| `symmetry=none\|h\|v\|c` | Mirror, as in pgfornament |
| `line width` | Stroke, scaled with the motif |
| `construction` | Draw the guiding circles and axes |

Package options: `print` (greyscale), `palette=canton` (default, deep blue and gold), `ink`, or `jade`.

## Motifs

| ids | category | names |
|-----|----------|-------|
| 1--7 | corner | banyan, kapok, bauhinia, lattice, fret, wave, banyan-square |
| 10--17 | edge | banyan, kapok, fret, wave, coin, lattice, lychee, banyan-square |
| 20--25 | divider | kapok, coin, wave-crest, banyan-tree, seal, banyan-square |
| 30--39, 44 | rosette | kapok, bauhinia, chrysanthemum, lotus, lattice-medallion, coin, lychee, wok-ear, junk-sail, abacus, coin-fractal |
| 40--43 | fleuron | kapok-bud, plum, rhombus, coin-dot |

`\cantoornamentlist{corner}` expands to the ids in a category.
`\cantoornamentname{1}` and `\cantoornamentnat{1}` report the name and the
natural size.

## Frames

```latex
\cantoframe[corner=1, edge=10, width=9cm, height=5cm]{...}
\cantoframepreset{banyan}   % or kapok, lingnan, harbour, merchant
\cantoborder{nodeA}{nodeB}{north}{13}
\cantopagecorners{1}
```

Edge motifs tile by an integer count of periods, each stretched to fit the run.

## Build

```shell
make lint    # geometry-only check
make test    # pdflatex, xelatex, lualatex
make doc     # out/cantoornament-doc.pdf
make dist    # out/cantoornament.zip
```

## Files

| Path | Role |
|------|------|
| `tex/cantoornament.sty` | Public macros and the registry |
| `tex/cantoornament-geometry.tex` | The only drawing primitives |
| `tex/cantoornament-palette.tex` | 廣彩 colours |
| `tex/cantoornament-flora.tex` | Banyan, kapok, bauhinia, lotus, chrysanthemum, lychee |
| `tex/cantoornament-lingnan.tex` | Lattice, fret, wok-ear |
| `tex/cantoornament-maritime.tex` | Waves, junk sail |
| `tex/cantoornament-merchant.tex` | Coin, abacus, seal, fleurons |
| `tex/cantoornament-layout.tex` | Frames, borders, dividers, page corners |
| `doc/cantoornament-doc.tex` | Catalog and anatomy plates |
| `tools/check-primitives.py` | Forbids free curves and imported art |
