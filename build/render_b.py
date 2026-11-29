"""STYLE B renderer: bold front page for Saturday 28 November 2026 (1024x1024 PNG).

Usage: python3 build/render_b.py <map.json> <out.png>
8 large drawn panels for the day's biggest stories, a huge date, a compact map with numbered
panel markers and dots for every brief, key numbers, and one-line briefs by region.
"""
import html
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from icons import icon  # noqa: E402
import stories_b as B  # noqa: E402
from scenes import SCENES  # noqa: E402
from scenes_rich import RICH  # noqa: E402
from mapdata import project  # noqa: E402

COL = {
    "Europe": "#1f5fa8",
    "Caucasus & C. Asia": "#7d6608",
    "Middle East": "#d0611a",
    "Africa": "#2c8a3e",
    "East Asia": "#c0202e",
    "South Asia": "#a3277a",
    "Southeast Asia": "#0e8a8a",
    "Latin America": "#d63a73",
    "Oceania": "#2f93cf",
    "Caucasus & Central Asia": "#7d6608",
    "North America": "#5b3fa8",
    "Americas": "#5b3fa8",
    "Markets & Science": "#444444",
}
e = html.escape
N_STORIES = len(B.PANELS) + sum(len(v) for _, v in B.BRIEFS)


def map_svg(m):
    w = m["w"]
    out = [f'<svg viewBox="0 22 {w} 208" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="0" y="0" width="{w}" height="260" fill="#eaf2f8"/>')
    out.append(f'<path d="{m["path"]}" fill="#d9d1bf" stroke="#a89f8c" stroke-width="0.5"/>')
    for reg, items in B.BRIEFS:
        for _, _, lon, lat in items:
            if lon is None:
                continue
            x, y = project(lon, lat)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.4" fill="{COL[reg]}" stroke="#fff" stroke-width="0.8"/>')
    for i, p in enumerate(B.PANELS, 1):
        x, y = project(p["lon"], p["lat"])
        dx, dy = p.get("off", (0, 0))
        c = COL[p["region"]]
        if dx or dy:
            out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#111" stroke-width="1"/>')
        out.append(f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="9" fill="#111" stroke="{c}" stroke-width="2"/>')
        out.append(f'<text x="{x+dx:.1f}" y="{y+dy+3.9:.1f}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="11" fill="#fff">{i}</text>')
    out.append("</svg>")
    return "".join(out)


def panels_html():
    out = []
    for i, p in enumerate(B.PANELS, 1):
        c = COL[p["region"]]
        out.append(
            f'<div class="pn"><div class="art">{RICH.get(p["scene"]) or SCENES[p["scene"]]}</div>'
            f'<div class="pk" style="color:{c}"><i class="pnum" style="background:{c}">{i}</i>{e(p["kicker"])}</div>'
            f'<div class="ph">{e(p["head"])}</div>'
            f'<div class="pr"><b style="color:{c}">{e(p["num"])}</b><span>{e(p["numlab"])}</span></div></div>'
        )
    return "".join(out)


def briefs_html():
    by = dict(B.BRIEFS)
    out = []
    for regs in B.BRIEF_COLS:
        block = []
        for reg in regs:
            c = COL[reg]
            block.append(f'<div class="bh" style="color:{c};border-color:{c}">{e(reg)}</div>')
            for ic, txt, _, _ in by[reg]:
                block.append(f'<div class="b">{icon(ic, 13, c)}<span>{e(txt)}</span></div>')
        out.append(f'<div class="bc">{"".join(block)}</div>')
    return "".join(out)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;background:#fff;overflow:hidden}
body{font-family:'Inter',sans-serif;color:#141414;padding:8px 10px 0 10px;position:relative}
.mast{display:flex;align-items:center;justify-content:space-between;border-bottom:4px solid #141414;padding-bottom:2px}
.mast .side{width:118px;font-size:10px;font-weight:800;line-height:1.25;letter-spacing:.5px}
.mast .side.r{text-align:right}
.mast h1{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:57px;line-height:1;letter-spacing:-1px;white-space:nowrap;text-align:center}
.sub{display:flex;justify-content:space-between;font-size:11px;font-weight:800;letter-spacing:.6px;padding:3px 0;border-bottom:1px solid #141414}
.sub .red{color:#b3202e}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:6px 7px;margin-top:5px}
.pn{border:1px solid #9a9a9a;background:#fff;height:%(ph)spx;display:flex;flex-direction:column}
.pn .art{height:%(arth)spx;position:relative;overflow:hidden;border-bottom:1px solid #9a9a9a}
.pn .art svg{display:block}
.pnum{font-style:normal;display:inline-block;width:16px;height:16px;border-radius:8px;color:#fff;font-weight:900;font-size:10.5px;text-align:center;line-height:16px;margin-right:4px;letter-spacing:0;vertical-align:1px}
.pk{font-size:10px;font-weight:900;letter-spacing:1.2px;padding:3px 5px 0}
.ph{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:17.5px;line-height:1.06;padding:1px 6px 0;flex:1}
.pr{display:flex;align-items:center;gap:6px;padding:2px 6px 4px;border-top:1px dotted #bbb;margin:0 0 0}
.pr b{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:27px;line-height:1;white-space:nowrap}
.pr span{font-size:10px;font-weight:700;line-height:1.15;color:#333}
.low{display:flex;gap:10px;margin-top:7px}
.left{width:%(leftw)spx;flex:none}
.mh{font-size:10px;font-weight:900;letter-spacing:1.2px;display:flex;justify-content:space-between}
.map{height:%(maph)spx;border:1px solid #9a9a9a;margin-top:2px;overflow:hidden}
.mlg{font-size:9.6px;font-weight:700;color:#333;margin-top:2px;line-height:1.25}
.nums{display:grid;grid-template-columns:1fr 1fr;border-top:2px solid #141414;margin-top:4px}
.num{padding:3px 4px;border-bottom:1px solid #ccc}
.num:nth-child(odd){border-right:1px solid #ccc}
.num b{display:block;font-family:'Noto Serif Display','Noto Serif',serif;font-size:20px;font-weight:900;line-height:1}
.num span{font-size:9.6px;font-weight:700;color:#333;white-space:nowrap;display:block;overflow:hidden}
.briefs{flex:1;display:flex;gap:8px;min-width:0}
.bc{flex:1;min-width:0}
.btitle{font-size:10px;font-weight:900;letter-spacing:1.2px}
.bh{font-size:10.4px;font-weight:900;letter-spacing:1.2px;text-transform:uppercase;border-bottom:2px solid;margin:3px 0 1px}
.b{display:flex;gap:4px;align-items:center;font-size:11.3px;line-height:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;border-bottom:1px dotted #d0d0d0}
.b svg{flex:none}
.foot{position:absolute;left:10px;right:10px;bottom:4px;font-size:9.6px;color:#444;border-top:1px solid #141414;padding-top:2px;display:flex;justify-content:space-between}
"""


def page(m):
    css = CSS % B.LAYOUT
    nums = "".join(f'<div class="num"><b>{e(b)}</b><span>{e(t)}</span></div>' for b, t in B.NUMBERS)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="mast">
  <div class="side">THE WORLD<br>IN ONE DAY<br><span style="color:#b3202e">DAY 332, WK 48</span></div>
  <h1>Saturday 28 November 2026</h1>
  <div class="side r">WORLD NEWS<br>FRONT PAGE<br><span style="color:#b3202e">{N_STORIES} STORIES</span></div>
</div>
<div class="sub"><span class="red">THE DAY'S BIGGEST STORIES, DRAWN</span><span>{N_STORIES} DATED, SOURCED STORIES &middot; 10 REGIONS &middot; 20 FIELDS</span><span>DATE CHECK: ALL HAPPENED OR FIRST REPORTED 28.11.2026</span></div>
<div class="grid">{panels_html()}</div>
<div class="low">
  <div class="left">
    <div class="mh"><span>WHERE: PANELS 1&ndash;12 + BRIEF DOTS</span><span>28.11.26</span></div>
    <div class="map">{map_svg(m)}</div>
    <div class="nums">{nums}</div>
  </div>
  <div class="briefs">{briefs_html()}</div>
</div>
<div class="foot">{B.FOOTER}</div>
</body></html>"""


def main():
    mpath, out = sys.argv[1], sys.argv[2]
    m = json.load(open(mpath))
    hpath = "/tmp/" + os.path.basename(os.path.splitext(out)[0]) + "_b.html"
    open(hpath, "w").write(page(m))
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": 1024, "height": 1024}, device_scale_factor=1)
        pg.goto("file://" + hpath)
        pg.wait_for_timeout(300)
        info = pg.evaluate("""() => ({
          cols: [...document.querySelectorAll('.bc')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom)),
          left: Math.round(document.querySelector('.left').getBoundingClientRect().bottom),
          grid: Math.round(document.querySelector('.grid').getBoundingClientRect().bottom),
          foot: Math.round(document.querySelector('.foot').getBoundingClientRect().top),
          heads: [...document.querySelectorAll('.ph')].map(h => h.scrollHeight > h.clientHeight + 1),
          clipped: [...document.querySelectorAll('.b span')].filter(s => s.scrollWidth > s.parentElement.clientWidth - 17).map(s => s.textContent),
        })""")
        print(json.dumps(info))
        raw = pg.screenshot(clip={"x": 0, "y": 0, "width": 1024, "height": 1024})
        b.close()
    from PIL import Image

    im = Image.open(io.BytesIO(raw)).convert("RGB")
    q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes", im.size)


if __name__ == "__main__":
    main()
