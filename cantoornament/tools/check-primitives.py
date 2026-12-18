#!/usr/bin/env python3
"""Fail if a motif file uses free curves or imported artwork.

Motifs may be built only from circles, arcs, ellipses, triangles,
regular polygons, star polygons, and straight segments.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOTIFS = [
    ROOT / "tex" / "cantoornament-flora.tex",
    ROOT / "tex" / "cantoornament-lingnan.tex",
    ROOT / "tex" / "cantoornament-maritime.tex",
    ROOT / "tex" / "cantoornament-merchant.tex",
]

FORBIDDEN = [
    (r"\bcontrols\b", "cubic Bézier (controls)"),
    (r"\bplot\b", "plot"),
    (r"\\pgfpathcurveto", "pgfpathcurveto"),
    (r"\bdecorate\b", "decoration"),
    (r"\\includegraphics", "includegraphics"),
    (r"\bsvg\b", "svg"),
    (r"\bparabola\b", "parabola"),
    (r"to\s*\[", "bent to-path"),
    # TikZ curve operator is `..`, which is not the `...` of a foreach list.
    (r"(?<!\.)\.\.(?!\.)", "TikZ .. curve"),
]

def main() -> int:
    failed = False
    for path in MOTIFS:
        text = path.read_text(encoding="utf-8")
        # Strip comments so a comment may name a forbidden construct.
        stripped = "\n".join(
            line.split("%", 1)[0] for line in text.splitlines()
        )
        for pattern, label in FORBIDDEN:
            for match in re.finditer(pattern, stripped):
                line = stripped[: match.start()].count("\n") + 1
                print(f"{path}:{line}: forbidden {label}")
                failed = True
    if failed:
        return 1
    print("lint ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
