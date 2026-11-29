"""Render the 28 November 2026 world-news broadsheet to assets/entry.png (1024x1024).

Usage: python3 build/render.py <map.json> <out.png>
Builds an HTML page with inline SVG (map, icons, drawn lead scene), screenshots it with
headless Chromium (Playwright) at exactly 1024x1024, then palettises the PNG to stay < 1 MiB.
"""
import html
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from icons import icon  # noqa: E402
import stories as S  # noqa: E402
from mapdata import project  # noqa: E402

REGION_COLORS = {
    "Europe": "#1f5fa8",
    "Middle East": "#c2571a",
    "Africa": "#2c8a3e",
    "Asia-Pacific": "#b3202e",
    "Americas": "#6b3fa0",
    "World": "#4a4a4a",
}

e = html.escape


def map_svg(m):
    w, h = m["w"], m["h"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#eef4f8"/>')
    # graticule
    for lon in range(-150, 181, 30):
        pts = " ".join(f"{project(lon, la)[0]:.1f},{project(lon, la)[1]:.1f}" for la in range(-56, 79, 4))
        out.append(f'<polyline points="{pts}" fill="none" stroke="#d3dfe8" stroke-width="0.5"/>')
    for la in (-30, 0, 30, 60):
        y = project(0, la)[1]
        out.append(f'<line x1="0" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#d3dfe8" stroke-width="0.5"/>')
    out.append(f'<path d="{m["path"]}" fill="#d9d2c3" stroke="#a89f8c" stroke-width="0.4"/>')
    items = [S.LEAD] + S.STORIES
    for st in items:
        if st.get("lon") is None:
            continue
        x, y = project(st["lon"], st["lat"])
        dx, dy = st.get("off", (0, 0))
        col = REGION_COLORS[st["region"]]
        r = 6.4
        if dx or dy:
            out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="{col}" stroke-width="0.8"/>')
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.4" fill="{col}"/>')
        cx, cy = x + dx, y + dy
        lead = st is S.LEAD
        rr = r + 1.6 if lead else r
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr}" fill="{"#111" if lead else col}" stroke="#fff" stroke-width="1"/>')
        fs = 7.6 if st["n"] < 10 else 6.6
        out.append(f'<text x="{cx:.1f}" y="{cy+2.6:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{fs}" fill="#fff">{st["n"]}</text>')
    out.append("</svg>")
    return "".join(out)


def story_html(st):
    col = REGION_COLORS[st["region"]]
    return (
        f'<div class="st"><div class="badge" style="background:{col}">{st["n"]}</div>'
        f'<div class="sic">{icon(st["icon"], 17, col)}</div>'
        f'<div class="tx"><b>{e(st["head"])}</b> <span>{e(st.get("detail", ""))}</span></div></div>'
    )


def column_html(regions):
    parts = []
    for reg in regions:
        sts = [s for s in S.STORIES if s["region"] == reg]
        if not sts:
            continue
        col = REGION_COLORS[reg]
        label = S.REGION_LABELS.get(reg, reg)
        parts.append(f'<div class="reg"><div class="rh" style="color:{col};border-color:{col}">{e(label)}</div>')
        parts.extend(story_html(s) for s in sts)
        parts.append("</div>")
    return "".join(parts)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;background:#fff;overflow:hidden}
body{font-family:'Inter',sans-serif;color:#141414;padding:10px 14px 0 14px}
.mast{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:3px double #141414;padding-bottom:4px}
.mast .l{width:150px;display:flex;gap:6px;align-items:center;font-size:11px;font-weight:600;line-height:1.25;color:#333}
.cal{width:46px;border:2px solid #141414;border-radius:4px;text-align:center;overflow:hidden;flex:none}
.cal .m{background:#b3202e;color:#fff;font-size:10px;font-weight:900;letter-spacing:1px;line-height:13px}
.cal .d{font-family:'Noto Serif Display',serif;font-weight:900;font-size:24px;line-height:24px}
.cal .y{font-size:9px;font-weight:800;line-height:11px;padding-bottom:1px}
.mast .c{text-align:center;flex:1}
.mast .kick{font-family:'Inter';font-weight:800;font-size:12px;letter-spacing:3px;color:#b3202e}
.mast h1{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:41px;line-height:1.02;letter-spacing:-0.3px;white-space:nowrap}
.mast .r{font-size:11.5px;font-weight:700;text-align:right;line-height:1.3;color:#333;width:150px}
.datebar{display:flex;justify-content:space-between;font-size:11.5px;font-weight:700;padding:3px 0;border-bottom:1px solid #141414;letter-spacing:.3px}
.top{display:flex;gap:12px;margin-top:7px;height:%(toph)spx}
.lead{width:%(leadw)spx;display:flex;flex-direction:column}
.lead .lk{font-size:11px;font-weight:800;letter-spacing:1.6px;color:#c2571a}
.lead h2{font-family:'Noto Serif Display','Noto Serif',serif;font-weight:900;font-size:25px;line-height:1.05;margin:1px 0 4px}
.lead .ill{border:1px solid #bbb;height:%(illh)spx;overflow:hidden}
.lead p{font-size:12.4px;line-height:1.3;margin-top:4px}
.mapw{flex:1;display:flex;flex-direction:column}
.mapw .mh{font-size:11px;font-weight:800;letter-spacing:1.6px;color:#333;display:flex;justify-content:space-between}
.map{border:1px solid #bbb;margin-top:2px;overflow:hidden}
.legend{display:flex;gap:9px;font-size:10.5px;font-weight:700;margin-top:3px;flex-wrap:wrap}
.legend i{display:inline-block;width:9px;height:9px;border-radius:50%%;margin-right:3px;vertical-align:-1px}
.nums{display:flex;border-top:2px solid #141414;border-bottom:1px solid #141414;margin-top:6px}
.num{flex:1;padding:3px 6px;border-right:1px solid #ccc}
.num:last-child{border-right:none}
.num b{display:block;font-family:'Noto Serif Display','Noto Serif',serif;font-size:21px;font-weight:900;line-height:1.05}
.num span{font-size:10.5px;font-weight:600;line-height:1.15;display:block;color:#333}
.cols{display:flex;gap:10px;margin-top:5px}
.col{flex:1;min-width:0}
.reg{margin-bottom:4px}
.rh{font-size:11.5px;font-weight:900;letter-spacing:1.5px;text-transform:uppercase;border-bottom:2px solid;margin-bottom:2px;padding-bottom:1px}
.st{display:flex;gap:4px;align-items:flex-start;padding:2.5px 0;border-bottom:1px dotted #c8c8c8}
.badge{flex:none;min-width:17px;height:17px;border-radius:9px;color:#fff;font-size:10.5px;font-weight:800;text-align:center;line-height:17px;padding:0 2px}
.sic{flex:none;width:17px;height:17px}
.tx{font-size:11.6px;line-height:1.24}
.tx b{font-weight:800}
.tx span{color:#333}
.scene{border:1px solid #bbb;margin-top:5px;background:#f6f3ec}
.scene .cap{font-size:10.5px;font-weight:800;letter-spacing:.8px;padding:2px 5px;border-top:1px solid #bbb;background:#fff}
.foot{position:absolute;left:14px;right:14px;bottom:5px;font-size:10px;color:#444;border-top:1px solid #141414;padding-top:2px;display:flex;justify-content:space-between}
"""


def page(m):
    lead = S.LEAD
    css = CSS % S.LAYOUT
    cols = "".join(f'<div class="col">{column_html(c)}{S.EXTRAS.get(i, "")}</div>' for i, c in enumerate(S.COLUMNS))
    nums = "".join(f'<div class="num"><b>{e(b)}</b><span>{e(t)}</span></div>' for b, t in S.NUMBERS)
    legend = "".join(
        f'<span><i style="background:{REGION_COLORS[r]}"></i>{e(S.REGION_LABELS.get(r, r))}</span>' for r in REGION_COLORS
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
    <div class="mh"><span>WHERE IT HAPPENED &middot; NUMBERS MATCH THE STORIES BELOW</span><span>28.11.2026</span></div>
    <div class="map" style="height:{S.LAYOUT['maph']}px">{map_svg(m)}</div>
    <div class="legend">{legend}</div>
    {S.MAP_EXTRA}
  </div>
</div>
<div class="nums">{nums}</div>
<div class="cols">{cols}</div>
<div class="foot">{S.FOOTER}</div>
</body></html>"""


def main():
    mpath, out = sys.argv[1], sys.argv[2]
    m = json.load(open(mpath))
    doc = page(m)
    hpath = os.path.splitext(out)[0] + ".html"
    open(hpath, "w").write(doc)
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": 1024, "height": 1024}, device_scale_factor=1)
        pg.goto("file://" + os.path.abspath(hpath))
        pg.wait_for_timeout(300)
        overflow = pg.evaluate(
            "() => [...document.querySelectorAll('.col')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom))"
        )
        print("column bottoms:", overflow, "foot top:", pg.evaluate("() => Math.round(document.querySelector('.foot').getBoundingClientRect().top)"))
        raw = pg.screenshot(clip={"x": 0, "y": 0, "width": 1024, "height": 1024})
        b.close()
    from PIL import Image

    im = Image.open(io.BytesIO(raw)).convert("RGB")
    q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes", im.size)


if __name__ == "__main__":
    main()
