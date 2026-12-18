# Cantonese Ornamentation

LaTeX catalog showcasing three ornament libraries:

- **pgfhan** — 78 Chinese traditional motifs from upstream pgfornament
- **cantonese** — traced Cantonese motifs from [`cantonese-pgfornament/`](cantonese-pgfornament/)
- **cantoornament** — geometric Cantonese motifs from [`cantoornament/`](cantoornament/), usable in any LaTeX document

SVG → PGF conversion lives in the sibling repo [`canto-pfg-generator`](../canto-pfg-generator/).

## Build catalog

Requires XeLaTeX, TikZ, and initialized git submodules:

```shell
git submodule update --init --recursive
xelatex -output-directory=out cantonese-ornamentation.tex
xelatex -output-directory=out cantonese-ornamentation.tex
```

Output: `out/cantonese-ornamentation.pdf`

## Asset pipeline (SVG → PGF)

Design and convert ornaments in `canto-pfg-generator/`, then copy manually:

```shell
# In canto-pfg-generator/
python tools/build.py --id 12

# Copy into LaTeX package
cp generated/cantonese/*.pgf ../cantonese-ornamentation/cantonese-pgfornament/generic/cantonese/
cp generated/cantonese/*.dim.json ../cantonese-ornamentation/cantonese-pgfornament/generic/cantonese/

# Regenerate dimension table
cd ../cantonese-ornamentation/cantonese-pgfornament
python3 tools/gen-library.py
```

## Layout

| Path | Purpose |
|------|---------|
| `cantonese-ornamentation.tex` | Catalog root (pgfhan + cantonese) |
| `preamble/pgfornament.tex` | Package setup + catalog grid macros |
| `sections/` | Ornament groupings |
| `cantonese-pgfornament/` | LaTeX runtime package (copied `.pgf` assets) |
| `cantoornament/` | Public geometric ornament package (circles, polygons, no traces) |

## Package usage

```latex
\usepackage[object=pgfhan]{pgfornament}
\usepackage{cantoneseornament}
\cantoneseornament[width=2cm, color=Maroon]{1}
```

## Geometric package

[`cantoornament/`](cantoornament/) needs only TikZ. See its README for the id table.

```latex
\usepackage{cantoornament}
\cantoornament[width=2cm]{kapok}
\cantoframe[corner=2, edge=11, width=8cm, height=4cm]{Text}
```
