"""Draw red rectangles + arrows on audit screenshots.

Coordinates are measured from the live DOM via Playwright, so each rectangle
wraps the actual element at the exact position it appears in the screenshot.
No text labels on the images — annotations are purely visual pointers.

Usage:
  1. Capture screenshots into ./screenshots/ (see PLAYBOOK §6).
  2. Get element rects from the browser:
       el.getBoundingClientRect() → {x, y, width, height}
  3. Fill `JOBS` at the bottom of this file with one entry per screen.
  4. Run:  python scripts/annotate.py
     (pass --shots <dir> to override the default ./screenshots path)

Style constants follow PLAYBOOK §11.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw

# ---- Style (PLAYBOOK §11) -------------------------------------------------

RED = (220, 38, 38, 255)   # #DC2626
LINE_W_DESKTOP = 4
LINE_W_MOBILE = 3
ARROW_W = 5
PAD = 8
GAP = 18                   # gap between arrow tip and rect edge
LEN = 90                   # arrow length tail→tip


# ---- Drawing primitives ---------------------------------------------------

def _arrow(draw: ImageDraw.ImageDraw, tail, head, color=RED, width=ARROW_W):
    draw.line([tail, head], fill=color, width=width)
    dx, dy = head[0] - tail[0], head[1] - tail[1]
    ang = math.atan2(dy, dx)
    sz = 20
    spread = math.radians(28)
    p1 = (head[0] - sz * math.cos(ang - spread),
          head[1] - sz * math.sin(ang - spread))
    p2 = (head[0] - sz * math.cos(ang + spread),
          head[1] - sz * math.sin(ang + spread))
    draw.polygon([head, p1, p2], fill=color)


def boxed(draw: ImageDraw.ImageDraw, rect, pad=PAD,
          color=RED, width=LINE_W_DESKTOP):
    """Draw a rectangle, padded outward from the element's own bounding rect."""
    x, y, w, h = rect
    box = (x - pad, y - pad, x + w + pad, y + h + pad)
    draw.rectangle(box, outline=color, width=width)
    return box


def arrow_to(draw: ImageDraw.ImageDraw, box, side="left", color=RED):
    """Draw an arrow pointing at `box` from outside on the given side."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if side == "left":
        head = (x0 - GAP, cy)
        tail = (max(head[0] - LEN, 10), cy)
    elif side == "right":
        head = (x1 + GAP, cy)
        tail = (head[0] + LEN, cy)
    elif side == "top":
        head = (cx, y0 - GAP)
        tail = (cx, max(head[1] - LEN, 10))
    else:  # bottom
        head = (cx, y1 + GAP)
        tail = (cx, head[1] + LEN)
    _arrow(draw, tail, head, color=color)


# ---- File I/O -------------------------------------------------------------

def annotate(shots_dir: Path, filename: str, callback):
    src = shots_dir / filename
    if not src.exists():
        print(f"  !! missing: {src}")
        return
    img = Image.open(src).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    callback(draw, img.size)
    out = Image.alpha_composite(img, overlay)
    dest = shots_dir / filename.replace(".png", "-annotated.png")
    out.convert("RGB").save(dest, "PNG", optimize=True)
    print(f"  -> {dest.name}")


# ---- JOBS -----------------------------------------------------------------
# Replace the examples below with one callback per screen you need annotated.
# Each callback receives (draw, size) where size == (width, height) in px.
# Use `boxed(draw, (x, y, w, h), width=LINE_W_DESKTOP_or_MOBILE)` and
# `arrow_to(draw, box, side="left|right|top|bottom")`.

def example_desktop_hero(draw, size):
    # Example: CTA button at DOM rect (530, 578, 380, 61)
    box = boxed(draw, (530, 578, 380, 61))
    arrow_to(draw, box, "bottom")


def example_mobile_detail(draw, size):
    box = boxed(draw, (16, 706, 358, 52), pad=4, width=LINE_W_MOBILE)
    arrow_to(draw, box, "left")


JOBS: list[tuple[str, callable]] = [
    # ("01-landing-desktop.png", example_desktop_hero),
    # ("m03-detail-mobile.png", example_mobile_detail),
]


# ---- Entry point ----------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Annotate audit screenshots.")
    ap.add_argument("--shots", default="screenshots",
                    help="directory with *.png (default: ./screenshots)")
    args = ap.parse_args()
    shots_dir = Path(args.shots).resolve()
    if not JOBS:
        print("No JOBS defined. Edit scripts/annotate.py → JOBS.")
        return
    for name, cb in JOBS:
        print(f"annotating {name}...")
        annotate(shots_dir, name, cb)
    print("done.")


if __name__ == "__main__":
    main()
