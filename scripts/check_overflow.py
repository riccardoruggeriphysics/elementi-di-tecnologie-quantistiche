#!/usr/bin/env python3
"""Find equations/text that overflow the page margin in build/main.pdf.

LaTeX's own "Overfull \\hbox" warning is unreliable for this document: a
display equation wider than \\linewidth often does not trigger it at all
(depends on how amsmath constructs the box), so "compiles with zero
warnings" does not mean "nothing overflows". This checks the actual glyph
coordinates against the real page margins instead.

Usage:
    python3 scripts/check_overflow.py [threshold_pt]

Requires: pip install pymupdf
"""
import sys

import pymupdf as fitz

PDF_PATH = "build/main.pdf"
CM = 28.3465
# Must match the geometry in preamble/style.tex (original notes layout,
# one-sided: left = right = 2.5 cm).
INNER = 2.5 * CM
OUTER = 2.5 * CM
TOL = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0

doc = fitz.open(PDF_PATH)

# Page -> chapter, from the PDF outline (top-level bookmarks).
toc = doc.get_toc(simple=True)  # [[level, title, page1based], ...]
chapter_starts = sorted((t[2], t[1]) for t in toc if t[0] == 1)


def chapter_for(page1):
    name = "?"
    for start, title in chapter_starts:
        if start <= page1:
            name = title
        else:
            break
    return name


results = []
for pno in range(len(doc)):
    page = doc[pno]
    pw = page.rect.width
    printed_odd = pno % 2 == 0
    right_margin = OUTER if printed_odd else INNER
    right_x = pw - right_margin

    for block in page.get_text("dict").get("blocks", []):
        for line in block.get("lines", []):
            full_line_text = "".join(s["text"] for s in line["spans"])
            for span in line.get("spans", []):
                x0, y0, x1, y1 = span["bbox"]
                if x1 > right_x + TOL and span["text"].strip():
                    results.append((pno + 1, x1 - right_x, y0, full_line_text.strip()))

# Dedupe: keep the worst overflow per (page, source line).
best = {}
for page1, over, y0, text in results:
    key = (page1, round(y0))
    if key not in best or over > best[key][0]:
        best[key] = (over, text)

rows = sorted(((p, y, *v) for (p, y), v in best.items()), key=lambda r: -r[2])

print(f"Threshold: {TOL:.0f}pt (below this is almost always justification noise "
      f"or an equation-number tag, not real overflow)\n")
print(f"{'pag':>4}  {'pt':>6}  chapter / line")
for page1, _y, over, text in rows:
    print(f"{page1:>4}  {over:6.1f}  [{chapter_for(page1)}] {text[:100]}")
if not rows:
    print("(none)")
