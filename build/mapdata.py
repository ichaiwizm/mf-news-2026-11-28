"""Project Natural Earth 1:110m land polygons to an SVG path (Natural Earth projection).

Usage: python3 build/mapdata.py <ne_110m_land.geojson> <out.json>
The output holds the path string plus the projection box so render.py can place markers.
"""
import json
import math
import sys

# Map box in SVG units
W, H = 480.0, 250.0
LAT_MIN, LAT_MAX = -56.0, 78.0


def ne_proj(lon, lat):
    """Natural Earth projection (Savric et al.), returns raw x, y."""
    p = math.radians(lat)
    l = math.radians(lon)
    p2 = p * p
    p4 = p2 * p2
    x = l * (0.8707 - 0.131979 * p2 + p4 * (-0.013791 + p4 * (0.003971 * p2 - 0.001529 * p4)))
    y = p * (1.007226 + p2 * (0.015085 + p4 * (-0.044475 + 0.028874 * p2 - 0.005916 * p4)))
    return x, y


X0, _ = ne_proj(-180, 0)
X1, _ = ne_proj(180, 0)
_, Y1 = ne_proj(0, LAT_MAX)
_, Y0 = ne_proj(0, LAT_MIN)


def project(lon, lat):
    lat = max(LAT_MIN - 2, min(LAT_MAX + 2, lat))
    x, y = ne_proj(lon, lat)
    sx = (x - X0) / (X1 - X0) * W
    sy = (Y1 - y) / (Y1 - Y0) * H
    return sx, sy


def ring_path(ring):
    pts = [project(lon, lat) for lon, lat in ring]
    out = []
    last = None
    for i, (x, y) in enumerate(pts):
        cur = (round(x, 1), round(y, 1))
        if cur == last:
            continue
        out.append(("M" if i == 0 else "L") + f"{cur[0]:g},{cur[1]:g}")
        last = cur
    return "".join(out) + "Z"


def main():
    src, dst = sys.argv[1], sys.argv[2]
    data = json.load(open(src))
    parts = []
    for f in data["features"]:
        g = f["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            ring = poly[0]
            if all(lat < -60 for _, lat in ring):
                continue  # Antarctica is cropped off
            parts.append(ring_path(ring))
    json.dump({"w": W, "h": H, "path": "".join(parts)}, open(dst, "w"))
    print("map path chars:", sum(len(p) for p in parts))


if __name__ == "__main__":
    main()
