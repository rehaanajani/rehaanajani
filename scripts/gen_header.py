"""Render the profile header as SVG, with all text outlined to paths.

GitHub serves README images through a sanitising proxy that blocks web fonts,
so every glyph is converted to a path here. CSS animation inside the SVG still
runs, which is what keeps the typing cursor blinking.

The bottom-right line is the live part: update.py passes in the most recent
thing shipped, and the scheduled workflow re-renders both themes.
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets"

W, H = 1280, 300
PAD = 64

_fonts = {}


def font(kind):
    if kind not in _fonts:
        _fonts[kind] = TTFont(FONTS / "Typewriter.ttf")
    return _fonts[kind]


def text_path(kind, text, size, x, y, tracking=0.0):
    """Return (svg path d, advance width) for text with its baseline at y."""
    f = font(kind)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    scale = size / f["head"].unitsPerEm
    pen = SVGPathPen(gs)
    cursor = x
    for ch in text:
        name = cmap.get(ord(ch))
        if name is None:
            continue
        glyph = gs[name]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, y)))
        cursor += glyph.width * scale + tracking * size
    return pen.getCommands(), cursor - x


def right_aligned(kind, text, size, y, tracking):
    _, w = text_path(kind, text, size, 0, 0, tracking)
    d, _ = text_path(kind, text, size, W - PAD - w, y, tracking)
    return d, W - PAD - w


def render(theme, live):
    dark = theme == "dark"
    paper, edge = ("#1c1e2c", "#12131d") if dark else ("#ecdcb2", "#cfae78")
    ink = "#f1e3bd" if dark else "#1c1e2c"
    dim = "#b9ab86" if dark else "#5a4f3b"
    red = "#e0644f" if dark else "#97271a"

    name_d, name_w = text_path("type", "Rehaan Ajani", 92, PAD, 178)
    role_d, _ = text_path("type", "AI engineer and co-founder of NOETOS", 21, PAD, 76)
    co_d, _ = right_aligned("type", "MANTRA, TGOI and Zuraksha", 21, 76, 0)
    tag_d, _ = text_path("type", "B.Tech CSE (AI and ML), SRM. Chennai", 19, PAD, 258)
    live_d, live_x = right_aligned("type", live, 19, 258, 0)
    ticks = "".join(
        f'<path d="M{x} 0v{14 if i % 5 == 0 else 8}"/>' for i, x in enumerate(range(PAD, W - PAD + 1, 16))
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Rehaan Ajani. AI engineer and co-founder of NOETOS, Chennai. {live}.">
  <style>
    @keyframes type {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    .cursor {{ animation: type 1.1s linear infinite; }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; }} }}
  </style>
  <defs>
    <radialGradient id="p" cx="50%" cy="45%" r="75%">
      <stop offset="0.45" stop-color="{paper}"/>
      <stop offset="1" stop-color="{edge}"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" rx="14" fill="url(#p)"/>
  <g stroke="{dim}" stroke-width="1" opacity="0.55">{ticks}</g>
  <path d="{role_d}" fill="{dim}"/>
  <path d="{co_d}" fill="{dim}"/>
  <path d="{name_d}" fill="{ink}"/>
  <rect class="cursor" x="{PAD + name_w + 14:.0f}" y="172" width="46" height="9" fill="{red}"/>
  <path d="M{PAD} 214 C{PAD + 260} 209 {PAD + 620} 211 {W - PAD} 214 C{PAD + 700} 216 {PAD + 260} 220 {PAD} 214Z" fill="{ink}"/>
  <path d="{tag_d}" fill="{dim}"/>
  <path d="{live_d}" fill="{red}"/>
</svg>
'''


def write(live):
    for theme in ("dark", "light"):
        (OUT / f"header-{theme}.svg").write_text(render(theme, live))


if __name__ == "__main__":
    import sys

    write(sys.argv[1] if len(sys.argv) > 1 else "Shipping at NOETOS")
    print("ok")
