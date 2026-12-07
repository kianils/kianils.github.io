"""Generate the site's original pixel art as inline SVG includes.

Sprites are ASCII grids; each character maps to a CSS custom property so the
same art re-colors for day (light) and night (dark) themes.

    python3 tools/make_pixel_art.py      # writes _includes/pixel/*.svg
"""
import math
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent.parent / "_includes" / "pixel"

PALETTE = {
    "G": "var(--px-leaf)", "L": "var(--px-leaf-hi)", "d": "var(--px-leaf-lo)",
    "R": "var(--px-fruit)", "T": "var(--px-wood)", "r": "var(--px-roof)",
    "q": "var(--px-roof-lo)", "w": "var(--px-wall)", "b": "var(--px-wood)",
    "y": "var(--px-glass)", "D": "var(--px-door)", "k": "var(--px-gold)",
    "W": "var(--px-cloud)", "c": "var(--px-cloud-lo)", "p": "var(--px-pink)",
    "Y": "var(--px-gold)", "o": "var(--px-white)", "f": "var(--px-fence)",
    "K": "var(--px-ink)", "s": "var(--px-steel)", "B": "var(--px-screen)",
    "g": "var(--px-leaf)", "C": "var(--px-paper)", "h": "var(--px-hill-back)",
    "H": "var(--px-grass)", "P": "var(--px-path)", "m": "var(--px-chimney)",
}


def grid(art):
    rows = [r.replace(" ", ".") for r in art.strip("\n").split("\n")]
    width = max(len(r) for r in rows)
    return [r.ljust(width, ".") for r in rows]


def rects(art, ox=0, oy=0, palette=PALETTE):
    """Emit <rect>s, merging horizontal runs of the same color."""
    out = []
    for y, row in enumerate(grid(art)):
        x = 0
        while x < len(row):
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            run = 1
            while x + run < len(row) and row[x + run] == ch:
                run += 1
            out.append(f'<rect x="{ox + x}" y="{oy + y}" width="{run}" height="1" fill="{palette[ch]}"/>')
            x += run
    return "".join(out)


def size(art):
    g = grid(art)
    return len(g[0]), len(g)


TREE = """
....GGGGGG....
..GGLLGGGGGG..
.GGLLGGGGGGGG.
GGLLGGGGGRGGGG
GGGGGGGGGGGGGd
GGRGGGGGGGGGdd
GGGGGGGGGGGRdd
.GGGGGGGGGGdd.
..dGGGGGGddd..
....dddddd....
......TT......
......TT......
.....TTTT.....
"""

COTTAGE = """
...............mm.......
...............mm.......
..........rrrr.mm.......
........rrrrrrrrrr......
......rrrrrrrrrrrrrr....
....rrrrrrrrrrrrrrrrrr..
..rrrrrrrrrrrrrrrrrrrrrr
qqqqqqqqqqqqqqqqqqqqqqqq
.wwwwwwwwwwwwwwwwwwwwww.
.wwwwwwwwwwwwwwwwwwwwww.
.wwbbbbbwwwwwwwwwbbbbbw.
.wwbyyybwwwDDDDwwbyyybw.
.wwbyyybwwwDDDDwwbyyybw.
.wwbbbbbwwwDDDDwwbbbbbw.
.wwwwwwwwwwDDkDwwwwwwww.
.wwwwwwwwwwDDDDwwwwwwww.
"""

CLOUD = """
.....WWWW.........
...WWWWWWWW..WWW..
..WWWWWWWWWWWWWWW.
.WWWWWWWWWWWWWWWWW
WWWWWWWWWWWWWWWWWW
.cccccccccccccccc.
"""

FLOWER_P = """
.p.
pYp
.p.
.g.
"""

FLOWER_Y = """
.Y.
YoY
.Y.
.g.
"""

LEAF = """
..gg
.ggg
gggd
ggd.
d...
"""

ICONS = {
    "work": """
.KKKKKKKKKK.
.KBBBBBBBBK.
.KBgBBBBBBK.
.KBBgBBBBBK.
.KBgBBggBBK.
.KBBBBBBBBK.
.KKKKKKKKKK.
.....KK.....
...KKKKKK...
""",
    "fab": """
.KKKKKKKKK..
KssssssssK..
KsssssssssK.
KssssssssK..
.KKKKTKKKK..
....KTK.....
....KTK.....
....KTK.....
....KTK.....
....KTK.....
.....K......
""",
    "journal": """
.KKKKKKKKK..
KRRKCCCCCCK.
KRRKCKKKKCK.
KRRKCCCCCCK.
KRRKCKKKKCK.
KRRKCCCCCCK.
KRRKCKKKCCK.
KRRKCCCCCCK.
.KKKKKKKKK..
""",
    "heart": """
..pp...pp...
.pppp.pppp..
pppppppppppK
pppopppppppK
ppopppppppK.
.pppppppppK.
..pppppppK..
...pppppK...
....pppK....
.....pK.....
""",
    "chest": """
..KKKKKKKK..
.KTTTTTTTTK.
KTTTTTTTTTTK
KKKKKYYKKKKK
KTTTTYYTTTTK
KTTTTTTTTTTK
KTTTTTTTTTTK
KKKKKKKKKKKK
""",
    "letter": """
KKKKKKKKKKKK
KCKCCCCCCKCK
KCCKCCCCKCCK
KCCCKCCKCCCK
KCCCCKKCCCCK
KCCCCCCCCCCK
KKKKKKKKKKKK
""",
    "note": """
....KK.....
....KK.....
....KK.....
.KKKKKKK...
.K.....KK..
.K......K..
.KK....KK..
..KKKKKK...
""",
}


def svg(w, h, body, cls="", extra=""):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'shape-rendering="crispEdges" aria-hidden="true" focusable="false"{extra}>{body}</svg>')


def scene():
    W, H = 320, 120
    rnd = random.Random(7)
    parts = []

    # stars (only visible at night via CSS)
    stars = []
    for i in range(34):
        x, y = rnd.randrange(2, W - 2), rnd.randrange(2, 52)
        s = 1 if rnd.random() < .8 else 2
        stars.append(f'<rect class="star s{i % 4}" x="{x}" y="{y}" width="{s}" height="{s}" fill="var(--px-star)"/>')
    parts.append(f'<g class="stars">{"".join(stars)}</g>')

    # moon / sun
    parts.append('<g class="sun"><rect x="268" y="12" width="12" height="12" fill="var(--px-sun)"/>'
                 '<rect x="266" y="14" width="16" height="8" fill="var(--px-sun)"/>'
                 '<rect x="270" y="10" width="8" height="16" fill="var(--px-sun)"/></g>')

    # clouds (each drifts on its own CSS animation)
    for i, (cx, cy) in enumerate([(30, 14), (140, 26), (220, 8)]):
        parts.append(f'<g class="cloud c{i}">{rects(CLOUD, cx, cy)}</g>')

    def back(x):
        return int(round((70 + 9 * math.sin(x / 38) + 5 * math.sin(x / 15 + 1)) / 2) * 2)

    def front(x):
        return int(round((93 + 3 * math.sin(x / 29 + 2)) / 2) * 2)

    hill = "".join(f'<rect x="{x}" y="{back(x)}" width="4" height="{H - back(x)}" fill="var(--px-hill-back)"/>'
                   for x in range(0, W, 4))
    parts.append(hill)

    # distant trees on the back hill
    for tx in (96, 118, 150):
        tw, th = size(TREE)
        parts.append(f'<g class="far">{rects(TREE, tx, back(tx + 7) - th + 3)}</g>')

    ground = "".join(f'<rect x="{x}" y="{front(x)}" width="4" height="{H - front(x)}" fill="var(--px-grass)"/>'
                     for x in range(0, W, 4))
    parts.append(ground)
    # grass tufts
    tufts = []
    for x in range(2, W, 7):
        y = front(x) - 1
        tufts.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="var(--px-leaf-lo)"/>')
        tufts.append(f'<rect x="{x + 2}" y="{y + 4 + (x % 3)}" width="1" height="1" fill="var(--px-leaf-lo)"/>')
    parts.append("".join(tufts))

    # cottage + path
    cw, ch = size(COTTAGE)
    cx = 196
    cy = front(cx + 12) - ch + 1
    parts.append(rects(COTTAGE, cx, cy))
    door_x = cx + 11
    for i, y in enumerate(range(cy + ch, H, 2)):
        parts.append(f'<rect x="{door_x - i}" y="{y}" width="{4 + 2 * i}" height="2" fill="var(--px-path)"/>')

    # fence
    fx0, fx1 = 58, 118
    for x in range(fx0, fx1 + 1, 6):
        y = front(x) - 7
        parts.append(f'<rect x="{x}" y="{y}" width="2" height="8" fill="var(--px-fence)"/>'
                     f'<rect x="{x}" y="{y}" width="2" height="1" fill="var(--px-wood)"/>')
    for ry in (3, 6):
        for x in range(fx0, fx1, 2):
            parts.append(f'<rect x="{x}" y="{front(x) - 7 + ry - 1}" width="2" height="1" fill="var(--px-fence)"/>')

    # trees in the foreground
    for tx in (6, 30, 258, 290):
        tw, th = size(TREE)
        parts.append(rects(TREE, tx, front(tx + 7) - th + 1))

    # flowers
    for x in list(range(64, 116, 9)) + [150, 158, 171, 236, 246, 312]:
        fl = FLOWER_P if (x // 9) % 2 else FLOWER_Y
        parts.append(rects(fl, x, front(x) + 2 + (x % 5)))

    return svg(W, H, "".join(parts), "scene__svg", ' preserveAspectRatio="xMidYMax slice"')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scene.svg").write_text(scene())
    w, h = size(LEAF)
    leaf_pal = dict(PALETTE, g="currentColor", d="rgba(0,0,0,.25)")
    (OUT / "leaf.svg").write_text(svg(w, h, rects(LEAF, palette=leaf_pal), "leaf__svg"))
    for name, art in ICONS.items():
        w, h = size(art)
        (OUT / f"icon-{name}.svg").write_text(svg(w, h, rects(art), "pixel-icon"))
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
