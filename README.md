# Schematic figures for a mini review on confinement in reductive PFAS defluorination

Python code for the three schematic figures (Figs. 1, 4 and 6) of the mini review "When confinement helps reductive PFAS defluorination". The other figures in the review adapt published panels and are not included here.

| Script | Figure |
|---|---|
| `Figure_1.py` | Fig. 1. Chemical functions of productive confinement |
| `Figure_4.py` | Fig. 4. Terms that set fluoride release in a host system |
| `Figure_6.py` | Fig. 6. Measurements of confinement and fluorine fate |
| `common.py` | Shared icons, colors, text helpers and export settings |

## Run

Use Python 3.9 or later.

```sh
python -m pip install -r requirements.txt
python Figure_1.py
python Figure_4.py
python Figure_6.py
```

Each script writes PDF, SVG, PNG and TIFF files (600 dpi, 127 mm wide) to `output/`. The figures use Arial, with DejaVu Sans for the few subscript and superscript glyphs that Arial lacks. Without Arial, matplotlib substitutes another font and the spacing changes slightly.

## What the figures show

- Every box, arrow, symbol, curve and label is placed at explicit coordinates in millimeters, with the origin at the top left.
- The figures are conceptual. The curves in all three figures are illustrative and are not fitted to data, and the bar segments in Fig. 6c do not represent measured values.

## Use of AI tools

The code was written with the assistance of Claude (Anthropic).
