"""Draws the pictures for the README. They are illustrations, not game screenshots.

The coordinates in them are not typed by hand: they come from running the mod in
the simulated game from tests/simulate.py. The scenery is drawn here and uses no
artwork from Factorio.

    pip install lupa playwright
    python docs/screenshots/make.py      (set CHROME to use a Chrome you already have)
"""
import json
import os
import random
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent.parent
IMAGES = ROOT / "docs" / "images"
sys.path.insert(0, str(ROOT / "tests"))
from simulate import DECIMALS, ONE_LINE, SURFACE, run  # noqa: E402

VERSION = json.loads((ROOT / "info.json").read_text())["version"]
T = 56  # pixels per tile
X, Y = 10.6, -20.4  # where the player stands
PLANETS = {"nauvis": ("#5d5a35", "#66633b", "#54512f"), "platform": ("#39424b", "#414b55", "#323a42")}


def lines(surface="nauvis", **options):
    names = {"decimals": DECIMALS, "surface_name": SURFACE, "one_line": ONE_LINE}
    shown = run((X, Y, surface, {names[k]: v for k, v in options.items()}))[0]
    # The game translates this key. In English it is "Nauvis".
    return [s.replace("<space-location-name.nauvis>", "Nauvis") for s in shown]


def scene(columns, rows, left, top, surface="nauvis", factory=True):
    """Draws tiles from (left, top), with the player on tile 10, -21."""
    base, light, dark = PLANETS[surface]
    rng = random.Random(7)
    w, h = columns * T, rows * T
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect width="{w}" height="{h}" fill="{base}"/>']
    for r in range(rows):
        for c in range(columns):
            out.append(f'<rect x="{c*T}" y="{r*T}" width="{T}" height="{T}" fill="{rng.choice([base, light, dark])}"'
                       ' stroke="#000" stroke-opacity=".13"/>')

    def at(x, y):
        return (x - left) * T, (y - top) * T

    def machine(x, y, colour):
        px, py = at(x, y)
        s = 3 * T
        out.append(f'<g transform="translate({px},{py})"><rect x="5" y="9" width="{s-8}" height="{s-8}" rx="12" fill="#000" opacity=".35"/>'
                   f'<rect x="4" y="4" width="{s-8}" height="{s-8}" rx="12" fill="#767b7d" stroke="#2c2f31" stroke-width="3"/>'
                   f'<rect x="18" y="18" width="{s-36}" height="{s-36}" rx="8" fill="#585d60"/>'
                   f'<circle cx="{s/2}" cy="{s/2}" r="42" fill="{colour}" stroke="#2c2f31" stroke-width="4"/>'
                   f'<circle cx="{s/2}" cy="{s/2}" r="27" fill="none" stroke="#2c2f31" stroke-opacity=".55" stroke-width="11" stroke-dasharray="11 10.2"/>'
                   f'<circle cx="{s/2}" cy="{s/2}" r="9" fill="#2c2f31"/></g>')

    if factory:
        for c in range(columns):  # a belt carrying plates
            px, py = at(left + c, -19)
            out.append(f'<rect x="{px}" y="{py+3}" width="{T}" height="{T-6}" fill="#3c3c3a"/>'
                       f'<path d="M{px+14} {py+14}l14 14l-14 14" fill="none" stroke="#d9a521" stroke-width="6"/>'
                       f'<rect x="{px}" y="{py+3}" width="{T}" height="4" fill="#8b8b85"/><rect x="{px}" y="{py+T-7}" width="{T}" height="4" fill="#8b8b85"/>')
            if c % 3:
                out.append(f'<rect x="{px+30}" y="{py+10}" width="17" height="14" rx="3" fill="#c9733d" stroke="#6b3516" stroke-width="2"/>'
                           f'<rect x="{px+36}" y="{py+32}" width="17" height="14" rx="3" fill="#b9c4ca" stroke="#5c676d" stroke-width="2"/>')
        machine(13, -23, "#c98a2b")
        machine(17, -23, "#4e8fb5")
        machine(4, -23, "#6c9a4a")

    # The tile the player is on, and the player.
    px, py = at(10, -21)
    out.append(f'<rect x="{px+1.5}" y="{py+1.5}" width="{T-3}" height="{T-3}" fill="#ffb02e" fill-opacity=".22" stroke="#ffb02e" stroke-width="3"/>')
    px, py = at(X, Y)
    out.append(f'<g transform="translate({px},{py})"><ellipse cx="3" cy="6" rx="20" ry="16" fill="#000" opacity=".35"/>'
               '<rect x="-19" y="-10" width="38" height="21" rx="10" fill="#b5651d" stroke="#3a2110" stroke-width="2.5"/>'
               '<circle r="11.5" fill="#e59a3c" stroke="#3a2110" stroke-width="2.5"/>'
               '<path d="M-7 -5a9 9 0 0 1 14 0l-2 4h-10z" fill="#2f4550"/></g></svg>')
    return "".join(out)


STYLE = """<style>
* { box-sizing: border-box; } body { margin: 0; background: transparent; font-family: Inter, system-ui, sans-serif; }
#all { display: inline-block; padding: 8px; }
.w { overflow: hidden; border: 1px solid #c3cdd0; border-radius: 10px; background: #fff; }
.t { font-weight: 600; font-size: 13px; color: #17262b; text-align: center; padding: 7px; background: #e3e8e9; }
.v { position: relative; overflow: hidden; } svg { display: block; }
.hud { position: absolute; left: 14px; top: 11px; color: #fff; font-weight: 600; line-height: 1.35;
       text-shadow: 0 1px 2px #000, 0 0 5px #000; white-space: nowrap; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; padding: 14px; }
.c { border: 1px solid #c3cdd0; border-radius: 8px; overflow: hidden; }
.l { font-size: 14px; color: #17262b; padding: 9px 12px; } .l b { font-weight: 600; }
</style>"""


def view(shown, width, height, size, **where):
    text = "<br>".join(shown)
    return (f'<div class="v" style="width:{width}px;height:{height}px">{scene(**where)}'
            f'<div class="hud" style="font-size:{size}px">{text}</div></div>')


def window(width, inside):
    return (f'{STYLE}<div id="all"><div class="w" style="width:{width}px">'
            f'<div class="t">Coordinates {VERSION} · illustration</div>{inside}</div></div>')


def main():
    small = dict(columns=8, rows=4, left=5, top=-22, factory=False)
    card = lambda label, shown, **k: (  # noqa: E731
        f'<div class="c">{view(shown, 407, 130, 21, **{**small, **k})}<div class="l">{label}</div></div>')
    pictures = {
        "position": window(862, view(lines(), 860, 400, 26, columns=16, rows=8, left=4, top=-25)),
        "options": window(862, '<div class="grid">'
                          + card("<b>As installed</b>", lines())
                          + card("<b>Decimal places</b> set to 2", lines(decimals=2))
                          + card("<b>Show planet or platform</b> on", lines(surface_name=True))
                          + card("<b>Keep everything on one line</b> off, on a space platform",
                                 lines("platform", surface_name=True, one_line=False), surface="platform")
                          + "</div>"),
    }
    IMAGES.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME"))
        page = browser.new_context(device_scale_factor=2, viewport={"width": 1000, "height": 900}).new_page()
        for name, html in pictures.items():
            page.set_content(html)
            page.locator("#all").screenshot(path=IMAGES / f"{name}.png", omit_background=True)
        browser.close()
    (IMAGES / "versions.json").write_text(json.dumps({"coordinates": VERSION}) + "\n")


if __name__ == "__main__":
    main()
