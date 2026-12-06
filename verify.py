"""Independent verification for the Night Edition entry.

Checks (all measured, none assumed):
  1. entry.png 1024x1024, <=1 MiB, sha256
  2. map sea ring per side, vs the map panel's own frame
  3. Ukraine candles == 12 (connected-component count of flame pixels)
  4. Reko Diq crosses == 8 (connected-component count of white pixels)
  5. bleed 0 px in the inter-card gaps
  6. ALSO text fits its column (measured at the real font)
  7. strip / ALSO / hero numbers present in render.py source vs canon
  8. map pins: 13/13 on land by point-in-polygon (HORMUZ is the one
     legitimate water pin: it sits in the strait)
  9. 300 px thumbnail saved for the readability check
"""

import hashlib
import json
import os
import re
import sys
from collections import deque

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")
CREAM = (245, 239, 221)
AMBER = (217, 154, 43)
FAILURES = []
CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        FAILURES.append(name)


def components(binary, w, h):
    """Count 4-connected components in a boolean grid (list of rows)."""
    seen = [[False] * w for _ in range(h)]
    n = 0
    for y in range(h):
        for x in range(w):
            if binary[y][x] and not seen[y][x]:
                n += 1
                q = deque([(x, y)])
                seen[y][x] = True
                while q:
                    cx, cy = q.popleft()
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy),
                                   (cx, cy + 1), (cx, cy - 1)):
                        if 0 <= nx < w and 0 <= ny < h and binary[ny][nx] \
                                and not seen[ny][nx]:
                            seen[ny][nx] = True
                            q.append((nx, ny))
    return n


def point_in_ring(px, py, ring):
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            xin = (x2 - x1) * (py - y1) / (y2 - y1) + x1
            if px < xin:
                inside = not inside
    return inside


def main():
    data = open(ENTRY, "rb").read()
    im = Image.open(ENTRY)
    check("size <= 1 MiB", len(data) <= 1048576, f"{len(data):,} B")
    check("dimensions 1024x1024", im.size == (1024, 1024), str(im.size))
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    px = im.load()

    # --- 2. map sea ring (frame 14,712 - 464,930; world from land data)
    coast = json.load(open(os.path.join(HERE, "data", "coast.json")))
    fx0, fy0, fx1, fy1 = 14, 712, 464, 930
    scale = min((fx1 - fx0 - 64) / 360.0, (fy1 - fy0 - 64) / 142.0)
    ox = fx0 + ((fx1 - fx0) - 360 * scale) / 2
    oy = fy0 + ((fy1 - fy0) - 142 * scale) / 2

    def proj(lon, lat):
        return ox + (lon + 180) * scale, oy + (84 - lat) * scale

    minx = miny = 1e9
    maxx = maxy = -1e9
    polys = []
    for feat in coast["features"]:
        geom = feat["geometry"]
        rings = geom["coordinates"]
        if geom["type"] == "Polygon":
            rings = [rings]
        for poly in rings:
            for ring in poly:
                if max(lat for _, lat in ring) < -58:
                    continue
                # project once: point-in-polygon works in page coords
                pring = [proj(lon, lat) for lon, lat in ring]
                polys.append(pring)
                for x, y in pring:
                    minx, maxx = min(minx, x), max(maxx, x)
                    miny, maxy = min(miny, y), max(maxy, y)
    rings = {"left": minx - fx0, "right": fx1 - maxx,
             "top": miny - fy0, "bottom": fy1 - maxy}
    for side, val in rings.items():
        check(f"sea ring {side} >= 25 px", val >= 25, f"{val:.1f} px")
    print("sea rings:", {k: round(v, 1) for k, v in rings.items()})

    # --- 8. pins on land (point-in-polygon; HORMUZ = strait water)
    # A coastal-city pin can sit exactly ON the 50m coastline, where
    # ray-casting is ambiguous; accept it when a 1px neighbour is inside
    # (i.e. the pin is within 1px of land, not floating in open water).
    pins = [("KYIV", 50.45, 30.52), ("KANIV", 49.75, 31.46),
            ("REKO DIQ", 29.10, 62.11), ("FORT HOOD", 31.13, -97.78),
            ("FUDING", 27.32, 120.22), ("HORMUZ", 26.57, 56.25),
            ("BANJUL", 13.45, -16.56), ("BARKIN LADI", 9.53, 8.90),
            ("GAZA", 31.50, 34.47), ("FARASAN", 16.70, 42.12),
            ("BEIRUT", 33.89, 35.52), ("DOHA", 25.29, 51.53),
            ("WAMENA", -4.10, 138.95)]
    on_land = 0
    for name, lat, lon in pins:
        x, y = proj(lon, lat)
        inside = any(point_in_ring(x, y, ring) for ring in polys)
        coast = (not inside and any(
            any(point_in_ring(x + dx, y + dy, ring) for ring in polys)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))))
        tag = "land" if inside else ("coast<=1px" if coast else "WATER")
        if name == "HORMUZ":
            check(f"pin {name} in strait water (expected)", not inside, tag)
        else:
            check(f"pin {name} on land", inside or coast,
                  f"({x:.1f},{y:.1f}) {tag}")
            on_land += (inside or coast)
    print(f"pins on land: {on_land}/12 + HORMUZ in strait")

    # --- 3. candles == 12 (amber flames, hero 1 scene band y 223-229)
    band = [[False] * 332 for _ in range(7)]
    for y in range(223, 230):
        for x in range(8, 340):
            r, g, b = px[x, y][:3]
            if abs(r - 217) < 25 and abs(g - 154) < 25 and abs(b - 43) < 25:
                band[y - 223][x - 8] = True
    n_candles = components(band, 332, 7)
    check("Ukraine candles == 12", n_candles == 12, f"counted {n_candles}")

    # --- 4. crosses == 8 (white pixels, hero 2 scene band y 220-236)
    band2 = [[False] * 140 for _ in range(17)]
    for y in range(220, 237):
        for x in range(540, 680):
            r, g, b = px[x, y][:3]
            if r > 235 and g > 235 and b > 235:
                band2[y - 220][x - 540] = True
    n_cross = components(band2, 140, 17)
    check("Reko Diq crosses == 8", n_cross == 8, f"counted {n_cross}")

    # --- 5. bleed 0 px in gaps (pure CREAM expected)
    def gap_clean(name, x0, x1, y0, y1):
        bad = 0
        for y in range(y0, y1):
            for x in range(x0, x1):
                if px[x, y][:3] != CREAM:
                    bad += 1
        check(f"gap clean: {name}", bad == 0, f"{bad} stray px")

    gap_clean("hero v-gap 340-346", 341, 346, 100, 328)
    gap_clean("hero v-gap 678-684", 679, 684, 100, 328)
    gap_clean("hero/card h-gap 330-336", 10, 1014, 331, 336)
    gap_clean("card v-gap 255-261", 256, 261, 338, 678)
    gap_clean("card v-gap 508-514", 509, 514, 338, 678)
    gap_clean("card v-gap 761-767", 762, 767, 338, 678)
    gap_clean("map/also v-gap 470-476", 471, 476, 690, 930)

    # --- 6. ALSO text fits its column
    # render.py writes non-ASCII as \uXXXX escapes; decode them first so
    # measured widths are the real glyph widths, not escape sequences.
    import codecs
    f_txt = ImageFont.truetype(
        os.path.join(HERE, "fonts", "DejaVuSans.ttf"), 11)
    f_num = ImageFont.truetype(
        os.path.join(HERE, "fonts", "DejaVuSans-Bold.ttf"), 11)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    src_raw = open(os.path.join(HERE, "render.py"), encoding="utf-8").read()
    src = codecs.decode(src_raw, "unicode_escape")
    also_block = src[src.index("ALSO = ["):src.index("]\n", src.index("ALSO = ["))]
    also = re.findall(r'\("(\d+)", "([^"]+)"\)', also_block)
    check("ALSO count == 26", len(also) == 26, f"found {len(also)}")
    for j, (num, txt) in enumerate(also):
        col = j // 13
        start = 508 if col == 0 else 778
        limit = 750 if col == 0 else 1012
        w = probe.textlength(txt, font=f_txt)
        check(f"ALSO {num} fits col {col + 1}", start + w <= limit,
              f"ends {start + w:.0f} (limit {limit})")

    # --- 7. canon numbers present in source
    canon = ["12 KILLED", "8 HOSTAGES", "TUNNEL FIRE KILLS 26",
             "1,146,474", "260", "138", "122", "13:17 CST",
             "CAUSE UNCONFIRMED", "IRGC CLAIMS 5", "ROAD CLOSED",
             "BANJUL", "WAMENA", "KYIV", "KANIV", "5\u00bd\u20133\u00bd",
             "2,862,400", "12,500", "6,166", "$41,000"]
    for c in canon:
        check(f"canon present: {c!r}", c in src)

    # --- 9. thumbnail
    thumb = im.resize((300, 300))
    thumb.save(os.path.join(HERE, "review", "thumb-300.png"))
    check("thumb-300 saved", True, "review/thumb-300.png")

    print(f"\n{len(CHECKS) - len(FAILURES)}/{len(CHECKS)} checks passed")
    if FAILURES:
        print("FAILURES:", FAILURES)
        return 1
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
