"""Render the 28 November 2026 world-news broadsheet to an exact 1024x1024 PNG.

Usage: python3 build/render.py <map.json> <out.png>
Builds an HTML page with inline SVG (map, icons, drawn lead and scene strip), screenshots it with
headless Chromium (Playwright) at 1024x1024, then palettises the PNG to stay well under 1 MiB.
"""
import html
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from icons import icon  # noqa: E402
import stories as S  # noqa: E402
from scenes import SCENES  # noqa: E402
from mapdata import project  # noqa: E402

REGION_COLORS = {
    "Europe": "#1f5fa8",
    "Caucasus & Central Asia": "#7d6608",
    "Middle East": "#d0611a",
    "Africa": "#2c8a3e",
    "East Asia": "#c0202e",
    "South Asia": "#a3277a",
    "Southeast Asia": "#0e8a8a",
    "Oceania": "#2f93cf",
    "North America": "#5b3fa8",
    "Latin America": "#d63a73",
    "World": "#444444",
}

e = html.escape


def map_svg(m):
    w, h = m["w"], m["h"]
    vb_y, vb_h = S.MAP_VIEW
    out = [f'<svg viewBox="0 {vb_y} {w} {vb_h}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#eaf2f8"/>')
    for lon in range(-150, 181, 30):
        pts = " ".join(f"{project(lon, la)[0]:.1f},{project(lon, la)[1]:.1f}" for la in range(-56, 79, 4))
        out.append(f'<polyline points="{pts}" fill="none" stroke="#d3dfe8" stroke-width="0.5"/>')
    for la in (-30, 0, 30, 60):
        y = project(0, la)[1]
        out.append(f'<line x1="0" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#d3dfe8" stroke-width="0.5"/>')
    out.append(f'<path d="{m["path"]}" fill="#ddd6c6" stroke="#a89f8c" stroke-width="0.4"/>')
    for st in [S.LEAD] + S.STORIES:
        if st.get("lon") is None:
            continue
        x, y = project(st["lon"], st["lat"])
        dx, dy = st.get("off", (0, 0))
        col = "#111" if st is S.LEAD else REGION_COLORS[st["region"]]
        if dx or dy:
            out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="{col}" stroke-width="0.7"/>')
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.2" fill="{col}"/>')
        cx, cy = x + dx, y + dy
        r = 6.6 if st is S.LEAD else 5.2
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="#fff" stroke-width="0.8"/>')
        fs = 6.4 if st["n"] < 10 else 5.6
        out.append(f'<text x="{cx:.1f}" y="{cy+2.1:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{fs}" fill="#fff">{st["n"]}</text>')
    out.append("</svg>")
    return "".join(out)


def story_html(st):
    col = REGION_COLORS[st["region"]]
    det = st.get("detail", "")
    return (
        f'<div class="st"><div class="badge" style="background:{col}">{st["n"]}</div>'
        f'<div class="sic">{icon(st["icon"], 15, col)}</div>'
        f'<div class="tx"><b>{e(st["head"])}</b> <span>{e(det)}</span></div></div>'
    )


def column_html(regions):
    parts = []
    for reg in regions:
        sts = [s for s in S.STORIES if s["region"] == reg]
        col = REGION_COLORS[reg]
        parts.append(f'<div class="reg"><div class="rh" style="color:{col};border-color:{col}">{e(S.REGION_LABELS.get(reg, reg))}</div>')
        parts.extend(story_html(s) for s in sts)
        parts.append("</div>")
    return "".join(parts)


def scenes_html():
    out = []
    for key, n, cap in S.SCENE_STRIP:
        st = next(s for s in S.STORIES if s["n"] == n) if n != 1 else S.LEAD
        col = REGION_COLORS[st["region"]] if n != 1 else "#111"
        out.append(
            f'<div class="sc"><div class="art">{SCENES[key]}</div>'
            f'<div class="cap"><i style="background:{col}">{n}</i>{e(cap)}</div></div>'
        )
    return "".join(out)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;background:#fff;overflow:hidden}
body{font-family:'Inter',sans-serif;color:#141414;padding:8px 12px 0 12px;position:relative}
.mast{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:3px double #141414;padding-bottom:3px}
.mast .l{width:160px;display:flex;gap:6px;align-items:center;font-size:10.5px;font-weight:700;line-height:1.25;color:#333}
.cal{width:44px;border:2px solid #141414;border-radius:4px;text-align:center;overflow:hidden;flex:none}
.cal .m{background:#b3202e;color:#fff;font-size:9.5px;font-weight:900;letter-spacing:1px;line-height:12px}
.cal .d{font-family:'Noto Serif Display',serif;font-weight:900;font-size:22px;line-height:22px}
.cal .y{font-size:8.5px;font-weight:800;line-height:10px;padding-bottom:1px}
.mast .c{text-align:center;flex:1}
.mast .kick{font-weight:800;font-size:11px;letter-spacing:3px;color:#b3202e}
.mast h1{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:40px;line-height:1.02;letter-spacing:-0.3px;white-space:nowrap}
.mast .r{width:160px;font-size:10.5px;font-weight:700;text-align:right;line-height:1.3;color:#333}
.datebar{display:flex;justify-content:space-between;font-size:10.5px;font-weight:800;padding:2px 0;border-bottom:1px solid #141414;letter-spacing:.3px}
.top{display:flex;gap:10px;margin-top:5px;height:%(toph)spx}
.lead{width:%(leadw)spx;display:flex;flex-direction:column}
.lead .lk{font-size:10.5px;font-weight:800;letter-spacing:1.4px;color:#c0202e}
.lead h2{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:22.5px;line-height:1.04;margin:1px 0 3px}
.lead .ill{border:1px solid #bbb;height:%(illh)spx;overflow:hidden}
.lead p{font-size:12.3px;line-height:1.3;margin-top:4px}
.mapw{flex:1;display:flex;flex-direction:column;min-width:0}
.mapw .mh{font-size:10.5px;font-weight:800;letter-spacing:1.2px;color:#333;display:flex;justify-content:space-between}
.map{border:1px solid #bbb;margin-top:2px;overflow:hidden;height:%(maph)spx}
.legend{display:flex;flex-wrap:wrap;gap:2px 8px;font-size:10px;font-weight:700;margin-top:3px}
.legend i{display:inline-block;width:9px;height:9px;border-radius:50%%;margin-right:3px;vertical-align:-1px}
.nums{display:flex;border-top:2px solid #141414;border-bottom:1px solid #141414;margin-top:5px}
.num{flex:1;padding:2px 5px;border-right:1px solid #ccc}
.num:last-child{border-right:none}
.num b{display:block;font-family:'Noto Serif Display','Noto Serif',serif;font-size:19px;font-weight:900;line-height:1.05}
.num span{font-size:10px;font-weight:700;line-height:1.15;display:block;color:#333}
.strip{display:flex;gap:5px;margin-top:5px}
.sc{flex:1;min-width:0;border:1px solid #bbb}
.sc .art{height:%(sch)spx}
.sc .cap{font-size:9.6px;font-weight:800;line-height:1.15;padding:2px 3px;border-top:1px solid #bbb;height:25px;overflow:hidden}
.sc .cap i{font-style:normal;display:inline-block;min-width:13px;height:13px;border-radius:7px;color:#fff;text-align:center;font-size:9px;line-height:13px;margin-right:3px;padding:0 2px}
.cols{display:flex;gap:9px;margin-top:4px}
.col{flex:1;min-width:0}
.reg{margin-bottom:3px}
.rh{font-size:10.6px;font-weight:900;letter-spacing:1.3px;text-transform:uppercase;border-bottom:2px solid;margin-bottom:1px;padding-bottom:0}
.st{display:flex;gap:3px;align-items:flex-start;padding:2px 0;border-bottom:1px dotted #c8c8c8}
.badge{flex:none;min-width:16px;height:16px;border-radius:8px;color:#fff;font-size:9.8px;font-weight:800;text-align:center;line-height:16px;padding:0 2px}
.sic{flex:none;width:15px;height:15px;margin-top:1px}
.tx{font-size:11.2px;line-height:1.2}
.tx b{font-weight:800}
.tx span{color:#333}
.foot{position:absolute;left:12px;right:12px;bottom:4px;font-size:9.6px;color:#444;border-top:1px solid #141414;padding-top:2px;display:flex;justify-content:space-between}
"""


def page(m):
    lead = S.LEAD
    css = CSS % S.LAYOUT
    cols = "".join(f'<div class="col">{column_html(c)}{S.EXTRAS.get(i, "")}</div>' for i, c in enumerate(S.COLUMNS))
    nums = "".join(f'<div class="num"><b>{e(b)}</b><span>{e(t)}</span></div>' for b, t in S.NUMBERS)
    legend = "".join(
        f'<span><i style="background:{c}"></i>{e(S.REGION_LABELS.get(r, r))}</span>' for r, c in REGION_COLORS.items()
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="mast">
  <div class="l"><div class="cal"><div class="m">NOV</div><div class="d">28</div><div class="y">SAT 2026</div></div><div>{S.MAST_LEFT}</div></div>
  <div class="c"><div class="kick">{e(S.KICKER)}</div><h1>Saturday 28 November 2026</h1></div>
  <div class="r">{S.MAST_RIGHT}</div>
</div>
<div class="datebar">{S.DATEBAR}</div>
<div class="top">
  <div class="lead">
    <div class="lk">{e(lead["kicker"])}</div>
    <h2>{e(lead["head"])}</h2>
    <div class="ill">{S.LEAD_SVG}</div>
    <p>{lead["body"]}</p>
  </div>
  <div class="mapw">
    <div class="mh"><span>WHERE IT HAPPENED &middot; NUMBERS MATCH THE STORIES</span><span>28.11.2026</span></div>
    <div class="map">{map_svg(m)}</div>
    <div class="legend">{legend}</div>
  </div>
</div>
<div class="nums">{nums}</div>
<div class="strip">{scenes_html()}</div>
<div class="cols">{cols}</div>
<div class="foot">{S.FOOTER}</div>
</body></html>"""


def main():
    mpath, out = sys.argv[1], sys.argv[2]
    m = json.load(open(mpath))
    doc = page(m)
    hpath = os.path.join("/tmp", os.path.basename(os.path.splitext(out)[0]) + ".html")
    open(hpath, "w").write(doc)
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": 1024, "height": 1024}, device_scale_factor=1)
        pg.goto("file://" + hpath)
        pg.wait_for_timeout(300)
        bottoms = pg.evaluate(
            "() => [...document.querySelectorAll('.col')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom))"
        )
        top = pg.evaluate("() => [Math.round(document.querySelector('.lead').scrollHeight), Math.round(document.querySelector('.top').getBoundingClientRect().height)]")
        foot = pg.evaluate("() => Math.round(document.querySelector('.foot').getBoundingClientRect().top)")
        print("column bottoms:", bottoms, "foot top:", foot, "lead content/box:", top)
        raw = pg.screenshot(clip={"x": 0, "y": 0, "width": 1024, "height": 1024})
        b.close()
    from PIL import Image

    im = Image.open(io.BytesIO(raw)).convert("RGB")
    q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes", im.size)


if __name__ == "__main__":
    main()
