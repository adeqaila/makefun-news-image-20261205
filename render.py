#!/usr/bin/env python3
"""Night Edition -- News Image, Saturday 5 December 2026.

Draws entry.png (1024x1024) from the locked 5-Dec canon. Flat illustrative
scenes, real-geography map (Natural Earth 50m land), 41 stories.

Palette: slate #232a35, cream paper #f5efdd, amber #d99a2b.
Run: python3 render.py  (writes entry.png next to this file)
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

# ---- palette ---------------------------------------------------------
SLATE = (35, 42, 53)        # #232a35 masthead / dark panels
SLATE_D = (22, 27, 35)
CREAM = (245, 239, 221)     # #f5efdd paper
CREAM2 = (236, 229, 204)    # card paper, slightly darker
CREAM3 = (226, 217, 186)    # deep cream for scene skies
AMBER = (217, 154, 43)      # #d99a2b
AMBER_D = (176, 120, 28)
INK = (30, 30, 28)
GREY = (96, 93, 84)
RED = (178, 52, 44)
RED_D = (140, 38, 32)
OCEAN = (183, 208, 223)     # map sea
OCEAN_D = (160, 190, 210)
LAND = (201, 185, 138)      # map land tan
LAND_BD = (170, 152, 105)
WHITE = (250, 248, 240)
YELLOW = (232, 196, 90)

# ---- fonts -----------------------------------------------------------
_FONTS = {}


def font(name, size):
    key = (name, size)
    if key not in _FONTS:
        path = os.path.join(HERE, "fonts", name)
        _FONTS[key] = ImageFont.truetype(path, size)
    return _FONTS[key]


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def text_w(draw, text, fnt):
    """Width of text in px."""
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading=None, align="left", width=None):
    """Draw wrapped lines; returns y after the last line."""
    if leading is None:
        leading = fnt.size + 3
    for line in lines:
        if align == "center":
            draw.text((x + (width - text_w(draw, line, fnt)) // 2, y), line,
                      font=fnt, fill=fill)
        elif align == "right":
            draw.text((x + width - text_w(draw, line, fnt), y), line,
                      font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_layer(w, h, bg):
    """A fresh layer for one scene; pasting it back can never bleed."""
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def paste(base, layer, x, y):
    base.paste(layer, (x, y))


# ---- map data --------------------------------------------------------
def load_land():
    with open(os.path.join(HERE, "data", "coast.json")) as fh:
        data = json.load(fh)
    polys = []
    for feat in data["features"]:
        geom = feat["geometry"]
        if geom is None:
            continue
        if geom["type"] == "Polygon":
            polys.append(geom["coordinates"])
        elif geom["type"] == "MultiPolygon":
            polys.extend(geom["coordinates"])
    return polys


LAND_POLYS = load_land()

# Map panel geometry (set in draw_map_panel): world lon -180..180,
# lat 84..-58 (Antarctica cut), sea ring target >= 32 px.
MAP_PINS = [
    # (label, lat, lon, label dx, label dy, anchor)
    ("KYIV", 50.45, 30.52, -8, -26, "c"),
    ("KANIV", 49.75, 31.46, 10, 12, "l"),
    ("REKO DIQ", 29.10, 62.11, 8, -8, "l"),
    ("FORT HOOD", 31.13, -97.78, -8, -20, "r"),
    ("FUDING", 27.32, 120.22, 8, 6, "l"),
    ("HORMUZ", 26.57, 56.25, 10, 10, "l"),
    ("BANJUL", 13.45, -16.56, -6, 12, "c"),  # nudged 2px E: disc centre on land
    ("BARKIN LADI", 9.53, 8.90, -10, 14, "c"),
    ("GAZA", 31.50, 34.47, -52, 8, "r"),
    ("FARASAN", 16.70, 42.12, 6, 14, "l"),
    ("BEIRUT", 33.89, 35.52, -58, -12, "r"),  # nudged 2px E: disc centre on land
    ("DOHA", 25.29, 51.53, 10, -14, "l"),
    ("WAMENA", -4.10, 138.95, 8, -6, "l"),
]


def project_factory(x0, y0, scale):
    def project(lon, lat):
        return (x0 + (lon + 180.0) * scale, y0 + (84.0 - lat) * scale)
    return project


# ---- canvas ----------------------------------------------------------
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# =====================================================================
# MASTHEAD
# =====================================================================
d.rectangle([0, 0, W, 58], fill=SLATE)
d.rectangle([0, 58, W, 60], fill=AMBER)
f_title = font(SERIF_B, 34)
d.text((14, 8), "THE WORLD IN ONE PAGE", font=f_title, fill=WHITE)
f_date = font(SANS_B, 15)
d.text((14, 40), "SATURDAY 5 DECEMBER 2026", font=f_date, fill=AMBER)
f_meta = font(SANS, 11)
meta = "41 STORIES  ·  13 PLACES  ·  ONE DAY"
d.text((W - 14 - text_w(d, meta, f_meta), 40), meta, font=f_meta,
       fill=(200, 198, 188))

# =====================================================================
# STRIP: SATURDAY IN NUMBERS
# =====================================================================
STRIP = [("12", "KILLED · UKRAINE"), ("8", "HOSTAGES · REKO DIQ"),
         ("26", "DEAD · FUJIAN"), ("\u226550", "KILLED · NIGERIA"),
         ("1,146,474", "VOTERS · GAMBIA"), ("260", "HUANG 'DON'T RECALL'")]
d.rectangle([0, 60, W, 98], fill=AMBER)
f_strip_lab = font(SANS_B, 10)
d.text((14, 66), "SATURDAY", font=f_strip_lab, fill=SLATE)
d.text((14, 80), "IN NUMBERS", font=f_strip_lab, fill=SLATE)
x = 120
for num, lab in STRIP:
    f_num = font(SANS_B, 25)
    f_lab = font(SANS_B, 9)
    d.text((x, 63), num, font=f_num, fill=SLATE)
    d.text((x, 88), lab, font=f_lab, fill=(74, 54, 12))
    x += max(text_w(d, num, f_num), text_w(d, lab, f_lab)) + 26

# =====================================================================
# HERO SCENES (332 x 148 each)
# =====================================================================
HERO_W, HERO_H = 332, 140
HERO_X = [8, 346, 684]
HERO_Y = 98


def hero_card(i, kicker, headline, deck):
    """Card frame + headline block under scene; returns text top y."""
    x = HERO_X[i]
    d.rectangle([x, 238, x + HERO_W, 330], fill=CREAM)
    d.rectangle([x, HERO_Y, x + HERO_W, 330], outline=SLATE, width=2)
    f_k = font(SANS_B, 10)
    d.text((x + 8, 244), kicker, font=f_k, fill=RED_D)
    f_h = font(SERIF_B, 18)
    y = draw_lines(d, wrap(d, headline, f_h, HERO_W - 16), x + 8, 258,
                   f_h, INK, leading=21)
    f_d = font(SANS, 11)
    draw_lines(d, wrap(d, deck, f_d, HERO_W - 16), x + 8, y + 2,
               f_d, GREY, leading=13)
    return x


# ---- H1: UKRAINE — skyline, smoke, dam, exactly 12 candles ----------
def scene_ukraine():
    img, s = scene_layer(HERO_W, HERO_H, (52, 62, 78))
    # dusk sky + distant fires
    s.rectangle([0, 0, HERO_W, 60], fill=(62, 70, 92))
    for bx, bw, bh in [(10, 34, 52), (52, 26, 70), (86, 40, 46),
                       (134, 30, 62), (172, 36, 48), (216, 28, 66),
                       (252, 38, 54), (298, 26, 44)]:
        s.rectangle([bx, 108 - bh, bx + bw, 108], fill=(28, 32, 46))
        for wy in range(108 - bh + 8, 104, 12):
            for wx in range(bx + 5, bx + bw - 4, 9):
                s.rectangle([wx, wy, wx + 3, wy + 4], fill=(232, 196, 90))
    # smoke plumes
    for cx, cy, r in [(70, 34, 16), (90, 22, 20), (190, 30, 18),
                      (210, 18, 22), (300, 36, 14)]:
        s.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 128))
    # dam wall + river + road-closed barrier
    s.rectangle([0, 104, HERO_W, 112], fill=(120, 128, 140))
    s.rectangle([0, 112, HERO_W, 122], fill=(90, 120, 150))
    s.rectangle([150, 100, 158, 112], fill=(217, 154, 43))
    s.rectangle([168, 100, 176, 112], fill=(217, 154, 43))
    s.text((186, 101), "ROAD CLOSED", font=font(SANS_B, 8), fill=WHITE)
    # exactly 12 candles along the bottom
    for i in range(12):
        cx = 16 + i * 26
        s.rectangle([cx, 131, cx + 7, 139], fill=(250, 248, 240))
        s.ellipse([cx + 1, 125, cx + 6, 131], fill=AMBER)
    return img


# ---- H2: REKO DIQ — mine camp, exactly 8 memorial crosses ------------
def scene_reko():
    img, s = scene_layer(HERO_W, HERO_H, (198, 172, 128))
    # sun + hills
    s.ellipse([282, 12, 316, 46], fill=(232, 196, 90))
    s.polygon([(0, 148), (0, 96), (90, 70), (180, 98), (260, 74),
               (332, 100), (332, 148)], fill=(168, 138, 96))
    # headframe (A-frame tower) + conveyor + truck
    s.line([(120, 100), (140, 34), (160, 100)], fill=(60, 52, 40), width=5)
    s.line([(140, 34), (140, 100)], fill=(60, 52, 40), width=4)
    s.rectangle([128, 26, 152, 36], fill=(60, 52, 40))
    s.line([(160, 96), (260, 66)], fill=(60, 52, 40), width=6)
    s.rectangle([238, 84, 292, 98], fill=(90, 78, 60))
    s.ellipse([246, 96, 258, 108], fill=(30, 30, 30))
    s.ellipse([276, 96, 288, 108], fill=(30, 30, 30))
    # evacuation tents
    for tx in (30, 62, 94):
        s.polygon([(tx, 118), (tx + 12, 96), (tx + 24, 118)],
                  fill=(245, 239, 221))
        s.line([(tx + 12, 96), (tx + 12, 88)], fill=(60, 52, 40), width=2)
    # exactly 8 white crosses (memorial row)
    for i in range(8):
        cx = 196 + i * 16
        s.rectangle([cx - 1, 122, cx + 1, 138], fill=WHITE)
        s.rectangle([cx - 5, 126, cx + 5, 128], fill=WHITE)
    s.text((196, 108), "8", font=font(SANS_B, 10), fill=WHITE)
    return img


# ---- H3: HASAN — firing squad of 5, clock 13:17 CST -------------------
def scene_hasan():
    img, s = scene_layer(HERO_W, HERO_H, (214, 206, 184))
    # ground + flag pole + US flag
    s.rectangle([0, 104, HERO_W, 140], fill=(150, 138, 108))
    s.rectangle([18, 18, 20, 108], fill=(60, 52, 40))
    for i in range(7):
        s.rectangle([22, 20 + i * 4, 62, 22 + i * 4],
                    fill=RED if i % 2 == 0 else WHITE)
    s.rectangle([22, 20, 40, 34], fill=(40, 60, 110))
    # firing squad: exactly 5 soldiers
    for i in range(5):
        bx = 96 + i * 26
        s.ellipse([bx + 1, 66, bx + 11, 76], fill=(52, 58, 52))   # helmet
        s.rectangle([bx, 76, bx + 12, 106], fill=(62, 68, 58))    # body
        s.line([(bx + 10, 82), (bx + 22, 70)], fill=(30, 30, 30), width=3)
        s.rectangle([bx + 2, 106, bx + 5, 112], fill=(30, 30, 30))
        s.rectangle([bx + 7, 106, bx + 10, 112], fill=(30, 30, 30))
    # clock: hands at 1:17
    cx, cy, r = 284, 62, 30
    s.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
              outline=SLATE, width=3)
    import math as _m
    ha = _m.radians((1 + 17 / 60.0) * 30.0 - 90)
    ma = _m.radians(17 * 6.0 - 90)
    s.line([(cx, cy), (cx + 14 * _m.cos(ha), cy + 14 * _m.sin(ha))],
           fill=INK, width=3)
    s.line([(cx, cy), (cx + 22 * _m.cos(ma), cy + 22 * _m.sin(ma))],
           fill=INK, width=2)
    s.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)
    s.text((256, 98), "13:17 CST", font=font(SANS_B, 12), fill=INK)
    return img


paste(img, scene_ukraine(), HERO_X[0], HERO_Y)
paste(img, scene_reko(), HERO_X[1], HERO_Y)
paste(img, scene_hasan(), HERO_X[2], HERO_Y)
hero_card(0, "UKRAINE  ·  KYIV + KANIV",
          "12 KILLED IN OVERNIGHT STRIKES",
          "Russia hits Kyiv and the Kaniv dam; 25 cruise missiles downed, "
          "123 drones shot down. Dam road closed.")
hero_card(1, "REKO DIQ  ·  BALOCHISTAN",
          "8 HOSTAGES KILLED IN MINE CAMP ATTACK",
          "Militants storm the camp; ~24 held, 7 attackers + 1 soldier "
          "dead; 1,000+ evacuated, Barrick halts work.")
hero_card(2, "FORT HOOD  ·  TEXAS",
          "HASAN EXECUTED BY FIRING SQUAD",
          "Died 13:17 CST — first US military execution since 1961. "
          "He killed 13 on this base in 2009.")

# =====================================================================
# STORY CARDS 4-15 (scene 92 x 112 left, text right)
# =====================================================================
CARD_W, CARD_H = 247, 112
CARD_X = [8, 261, 514, 767]
CARD_Y = [336, 452, 568]
SC_W = 92


def card_frame(cx, cy):
    d.rectangle([cx, cy, cx + CARD_W, cy + CARD_H], fill=CREAM2,
                outline=(150, 142, 118), width=1)


def draw_card(idx, scene_img, kicker, headline, deck, chip=None):
    cx = CARD_X[idx % 4]
    cy = CARD_Y[idx // 4]
    card_frame(cx, cy)
    paste(img, scene_img, cx + 1, cy + 1)
    tx = cx + SC_W + 6
    tw = CARD_W - SC_W - 12
    f_k = font(SANS_B, 9)
    d.text((tx, cy + 5), kicker, font=f_k, fill=RED_D)
    f_h = font(SANS_B, 12)
    y = draw_lines(d, wrap(d, headline, f_h, tw)[:3], tx, cy + 18,
                   f_h, INK, leading=14)
    f_d = font(SANS, 10)
    y = draw_lines(d, wrap(d, deck, f_d, tw)[:2], tx, y + 1,
                   f_d, GREY, leading=12)
    if chip:
        f_c = font(SANS_B, 9)
        d.text((tx, cy + CARD_H - 14), chip, font=f_c, fill=AMBER_D)


def sc_fujian():
    img, s = scene_layer(SC_W, CARD_H - 2, (40, 38, 44))
    s.polygon([(0, 112), (0, 30), (46, 6), (92, 30), (92, 112)],
              fill=(24, 24, 28))
    s.rectangle([30, 78, 62, 96], fill=(90, 78, 60))
    s.rectangle([34, 82, 58, 88], fill=(150, 190, 220))
    for fx, fy, r in [(46, 62, 12), (56, 52, 9), (38, 54, 8)]:
        s.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(232, 120, 30))
    s.ellipse([40, 40, 52, 52], fill=(120, 120, 128))
    s.ellipse([52, 30, 66, 44], fill=(140, 140, 148))
    return img


def sc_f16():
    img, s = scene_layer(SC_W, CARD_H - 2, (140, 180, 210))
    s.rectangle([0, 84, SC_W, 112], fill=(70, 110, 150))
    # jet: fuselage + swept wing + tail, side profile
    s.polygon([(12, 44), (66, 38), (78, 42), (66, 48), (30, 50),
               (18, 56), (14, 50)], fill=(52, 58, 66))
    s.polygon([(40, 40), (58, 26), (64, 40)], fill=(40, 46, 54))
    s.polygon([(16, 44), (10, 32), (16, 42)], fill=(40, 46, 54))
    s.ellipse([52, 38, 62, 44], fill=(180, 210, 230))
    # parachute + boat
    s.pieslice([58, 8, 84, 30], 180, 360, fill=(232, 120, 30))
    s.line([(64, 28), (70, 44)], fill=(60, 60, 60), width=1)
    s.line([(78, 28), (72, 44)], fill=(60, 60, 60), width=1)
    s.ellipse([68, 44, 74, 50], fill=(240, 240, 240))
    s.polygon([(10, 92), (34, 92), (30, 100), (14, 100)], fill=WHITE)
    s.rectangle([18, 86, 26, 92], fill=WHITE)
    return img


def sc_tanker():
    img, s = scene_layer(SC_W, CARD_H - 2, (150, 185, 210))
    s.rectangle([0, 76, SC_W, 112], fill=(70, 110, 150))
    s.polygon([(6, 76), (86, 76), (80, 90), (12, 90)], fill=(60, 52, 44))
    s.rectangle([58, 58, 76, 76], fill=(120, 110, 96))
    s.rectangle([62, 62, 74, 68], fill=(180, 210, 230))
    s.ellipse([38, 56, 52, 70], fill=(232, 120, 30))
    s.ellipse([44, 46, 58, 60], fill=(120, 120, 128))
    s.polygon([(14, 96), (28, 96), (25, 102), (17, 102)], fill=WHITE)
    return img


def sc_gambia():
    img, s = scene_layer(SC_W, CARD_H - 2, (232, 214, 170))
    s.ellipse([70, 8, 88, 26], fill=(232, 196, 90))
    s.rectangle([26, 66, 66, 96], fill=AMBER)
    s.rectangle([26, 66, 66, 72], fill=SLATE)
    s.rectangle([40, 58, 52, 66], fill=WHITE)
    s.rectangle([40, 50, 52, 58], fill=(250, 248, 240))
    for i, vx in enumerate((8, 74, 82)):
        s.ellipse([vx, 82, vx + 7, 89], fill=(120, 90, 60))
        s.rectangle([vx - 1, 89, vx + 8, 106], fill=(60, 90, 120)
                    if i % 2 else (150, 60, 50))
    s.text((8, 8), "VOTE", font=font(SANS_B, 10), fill=INK)
    return img


def sc_nigeria():
    img, s = scene_layer(SC_W, CARD_H - 2, (206, 178, 132))
    # burning hut
    s.polygon([(8, 62), (30, 38), (52, 62)], fill=(120, 84, 50))
    s.rectangle([14, 62, 46, 92], fill=(150, 110, 66))
    s.ellipse([24, 46, 36, 60], fill=(232, 120, 30))
    s.ellipse([32, 40, 42, 52], fill=(232, 160, 40))
    s.ellipse([30, 26, 44, 40], fill=(120, 120, 128))
    # two armed attackers
    for ax in (58, 72):
        s.ellipse([ax, 66, ax + 7, 73], fill=(52, 52, 48))
        s.rectangle([ax - 1, 73, ax + 8, 96], fill=(52, 52, 48))
        s.line([(ax + 7, 78), (ax + 16, 72)], fill=(30, 30, 30), width=2)
    # fleeing villager + Red Cross vehicle
    s.ellipse([58, 98, 64, 104], fill=(90, 60, 40))
    s.rectangle([59, 104, 63, 111], fill=(90, 60, 40))
    s.rectangle([66, 96, 90, 108], fill=WHITE)
    s.rectangle([76, 99, 79, 105], fill=RED)
    s.rectangle([74, 101, 81, 103], fill=RED)
    return img


def sc_gaza():
    img, s = scene_layer(SC_W, CARD_H - 2, (200, 210, 220))
    s.rectangle([0, 58, SC_W, 112], fill=(90, 130, 170))
    for tx in (8, 48):
        s.polygon([(tx, 78), (tx + 14, 52), (tx + 28, 78)],
                  fill=(245, 239, 221))
    for vx in (30, 62):
        s.ellipse([vx, 66, vx + 7, 73], fill=(90, 60, 40))
        s.rectangle([vx - 1, 73, vx + 8, 92], fill=(120, 90, 60))
        s.rectangle([vx - 1, 92, vx + 8, 96], fill=(90, 130, 170))
    s.ellipse([70, 84, 84, 92], fill=(220, 230, 240))
    return img


def sc_houthi():
    img, s = scene_layer(SC_W, CARD_H - 2, (150, 185, 210))
    s.rectangle([0, 78, SC_W, 112], fill=(70, 110, 150))
    s.rectangle([0, 66, SC_W, 74], fill=(120, 100, 72))
    for px in (10, 34, 58, 82):
        s.rectangle([px, 74, px + 4, 92], fill=(90, 76, 54))
    # missile arc + burst
    s.arc([30, 6, 86, 62], 180, 300, fill=(60, 60, 60), width=2)
    for ang in range(0, 360, 45):
        import math as _m
        x1 = 72 + 12 * _m.cos(_m.radians(ang))
        y1 = 34 + 12 * _m.sin(_m.radians(ang))
        s.line([(72, 34), (x1, y1)], fill=(232, 160, 40), width=2)
    s.ellipse([64, 26, 80, 42], fill=(232, 120, 30))
    return img


def sc_hezbollah():
    img, s = scene_layer(SC_W, CARD_H - 2, (214, 200, 160))
    s.rectangle([0, 0, SC_W, 40], fill=(90, 90, 100))
    s.rectangle([30, 88, 62, 104], fill=(90, 70, 50))
    s.ellipse([40, 66, 52, 78], fill=(120, 90, 60))
    s.rectangle([42, 78, 50, 90], fill=(200, 200, 200))
    for fx in (8, 76):
        s.rectangle([fx, 40, fx + 2, 76], fill=(60, 60, 60))
        s.polygon([(fx + 2, 40), (fx + 16, 46), (fx + 2, 52)],
                  fill=(232, 196, 40))
    for r, y in enumerate((84, 94, 104)):
        for cx in range(4 + r * 4, 90, 16):
            s.ellipse([cx, y, cx + 8, y + 8], fill=(120, 90, 60))
    return img


def sc_mi6():
    img, s = scene_layer(SC_W, CARD_H - 2, (180, 190, 205))
    s.rectangle([14, 62, 78, 104], fill=(90, 100, 110))
    s.rectangle([24, 44, 68, 62], fill=(110, 120, 130))
    s.rectangle([34, 28, 58, 44], fill=(130, 140, 150))
    for wy in range(66, 100, 10):
        for wx in range(18, 74, 10):
            s.rectangle([wx, wy, wx + 4, wy + 5], fill=(220, 220, 120))
    s.rounded_rectangle([60, 8, 88, 36], 4, fill=SLATE)
    s.ellipse([66, 16, 72, 22], fill=(120, 220, 200))
    s.ellipse([76, 16, 82, 22], fill=(120, 220, 200))
    s.rectangle([68, 28, 80, 30], fill=(120, 220, 200))
    return img


def sc_nvidia():
    img, s = scene_layer(SC_W, CARD_H - 2, (210, 200, 180))
    s.rectangle([8, 78, 84, 104], fill=(120, 90, 60))
    s.ellipse([38, 52, 52, 66], fill=(120, 90, 60))
    s.rectangle([36, 66, 54, 80], fill=(40, 40, 44))
    s.rectangle([10, 12, 44, 32], fill=SLATE)
    s.text((14, 16), "138\u00d7", font=font(SANS_B, 12), fill=AMBER)
    s.rectangle([50, 12, 84, 32], fill=SLATE)
    s.text((54, 16), "122\u00d7", font=font(SANS_B, 12), fill=AMBER)
    s.rectangle([30, 36, 60, 44], fill=(200, 200, 200))
    return img


def sc_faa():
    img, s = scene_layer(SC_W, CARD_H - 2, (170, 195, 215))
    s.rectangle([0, 88, SC_W, 112], fill=(120, 120, 120))
    s.rectangle([66, 30, 76, 88], fill=(100, 100, 105))
    s.ellipse([60, 18, 82, 32], fill=(180, 210, 230))
    s.polygon([(8, 52), (40, 48), (48, 51), (40, 55), (16, 56)],
              fill=WHITE)
    s.polygon([(52, 62), (80, 58), (86, 61), (80, 65), (58, 66)],
              fill=(200, 200, 200))
    s.rectangle([8, 8, 74, 26], fill=SLATE)
    s.text((12, 12), "CANCELLED", font=font(SANS_B, 9), fill=(232, 120, 90))
    return img


def sc_tianwen():
    img, s = scene_layer(SC_W, CARD_H - 2, (16, 20, 32))
    for sx, sy in [(10, 14), (30, 8), (52, 20), (74, 10), (84, 34),
                   (20, 40), (44, 52), (66, 62), (86, 78), (8, 70)]:
        s.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    s.ellipse([48, 62, 88, 96], fill=(140, 135, 125))
    s.ellipse([58, 70, 66, 78], fill=(110, 105, 95))
    s.ellipse([72, 80, 80, 88], fill=(110, 105, 95))
    s.rectangle([30, 40, 44, 52], fill=(200, 200, 200))
    s.rectangle([22, 43, 30, 49], fill=AMBER)
    s.rectangle([44, 43, 52, 49], fill=AMBER)
    s.line([(44, 50), (56, 64)], fill=(200, 200, 200), width=2)
    return img


CARDS = [
    (sc_fujian, "FUJIAN \u00b7 CHINA", "TUNNEL FIRE KILLS 26",
     "Truck blaze in Jikeng Tunnel; 22 at scene, 4 in hospital.",
     "26 DEAD"),
    (sc_f16, "HORMUZ \u00b7 F-16", "JET DOWN OVER THE STRAIT",
     "Pilot safe, rescue under way. Iran claim retracted.",
     "CAUSE UNCONFIRMED"),
    (sc_tanker, "HORMUZ \u00b7 TANKER", "TANKER HIT OFF FUJAIRAH",
     "Hit 18 mi off Fujairah; Desh Viraat, 33 crew safe.",
     "IRGC CLAIMS 5 \u00b7 UNVERIFIED"),
    (sc_gambia, "GAMBIA VOTES", "BARROW SEEKS 3RD TERM",
     "1,146,474 voters, 1,773 stations; polls 08:00\u201317:00 GMT.",
     None),
    (sc_nigeria, "NIGERIA \u00b7 PLATEAU", "\u226550 KILLED IN VILLAGE RAIDS",
     "Five villages in Barkin Ladi hit; local NGO counts 54.",
     None),
    (sc_gaza, "GAZA FLOODING", "FLOODS SWAMP THE CAMPS",
     "~1.4M displaced wade through flooded tents.",
     None),
    (sc_houthi, "HOUTHI\u2013SAUDI", "MISSILE HITS FARASAN PIER",
     "Saudi Red Sea pier struck in cross-border attack.",
     None),
    (sc_hezbollah, "LEBANON", "QASSEM OPENS POLITICAL CAMPAIGN",
     "Hezbollah chief turns to politics in Beirut.",
     None),
    (sc_mi6, "MI6 \u00b7 AI", "SPY CHIEF TAKES AI TO DOHA",
     "Metreweli pitches AI spycraft at the Doha Forum.",
     None),
    (sc_nvidia, "NVIDIA \u00b7 HEARING", "HUANG: \u2018I DON\u2019T RECALL\u2019 138\u00d7",
     "\u2018I do not know\u2019 122\u00d7 more in ~12 hours; 10-Q delayed.",
     "138\u00d7 + 122\u00d7 = 260"),
    (sc_faa, "US FLIGHTS", "3,500+ FLIGHTS CANCELLED",
     "After Friday\u2019s ~4h ground stop; 2,000+ delayed.",
     None),
    (sc_tianwen, "CHINA \u00b7 SPACE", "PROBE SAMPLES ASTEROID 2016 HO3",
     "Tianwen-2 tastes the rock; samples return 2027.",
     None),
]

for _i, (_fn, _k, _h, _dec, _chip) in enumerate(CARDS):
    draw_card(_i, _fn(), _k, _h, _dec, _chip)

# =====================================================================
# MAP PANEL (x 8-470, y 686-934) — real NE 50m land, 13 pins
# =====================================================================
def draw_map_panel():
    x0, y0, x1, y1 = 8, 686, 470, 934
    d.rectangle([x0, y0, x1, y0 + 22], fill=SLATE)
    d.text((x0 + 8, y0 + 5), "WHERE SATURDAY HAPPENED \u2014 13 PLACES",
           font=font(SANS_B, 11), fill=AMBER)
    fx0, fy0, fx1, fy1 = 14, 712, 464, 930
    d.rectangle([fx0, fy0, fx1, fy1], fill=OCEAN, outline=SLATE, width=2)
    # projection: lon -180..180, lat 84..-58; ring >= 32 px every side
    scale = min((fx1 - fx0 - 64) / 360.0, (fy1 - fy0 - 64) / 142.0)
    ox = fx0 + ((fx1 - fx0) - 360 * scale) / 2
    oy = fy0 + ((fy1 - fy0) - 142 * scale) / 2
    project = project_factory(ox, oy, scale)
    for poly in LAND_POLYS:
        for ring in poly:
            if max(lat for _, lat in ring) < -58:
                continue  # Antarctica cut
            pts = [project(lon, lat) for lon, lat in ring]
            if len(pts) >= 3:
                d.polygon(pts, fill=LAND, outline=LAND_BD)
    # New Guinea legibility (v3, Lead 6562): at this scale the island
    # is 2 px tall at Wamena's longitude (6 px at its widest) while a
    # pin is 9 px, so the pin read as floating in the sea -- the 30x30
    # window around it was 13% land. Dilate ONLY the main New Guinea
    # island ring (largest ring in lon 129..153, lat -12..0) by 2 px:
    # a standard small-feature generalisation -- shape, position and
    # orientation unchanged. Dilating the neighbouring islets too was
    # tested and REJECTED: the 1-2 px straits between them and
    # Australia chain into a false land bridge. No bridge is created
    # here (verified: zero continuous land columns NG -> Australia).
    ng_rings = []
    for poly in LAND_POLYS:
        for ring in poly:
            lons = [lon for lon, _ in ring]
            lats = [lat for _, lat in ring]
            if min(lons) >= 129.0 and max(lons) <= 153.0 \
                    and min(lats) >= -12.0 and max(lats) <= 0.0:
                ng_rings.append(ring)
    if ng_rings:
        main_ring = max(ng_rings, key=len)
        pts = [project(lon, lat) for lon, lat in main_ring]
        if len(pts) >= 3:
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    if dx == 0 and dy == 0:
                        continue
                    d.polygon([(x + dx, y + dy) for x, y in pts],
                              fill=LAND)
            d.polygon(pts, fill=LAND, outline=LAND_BD)
    # pins + labels (label x,y = top-left; leader pin -> label edge)
    # v3: cluster fanned out after v2 review (Yuko 6556 / Yuri 6558 /
    # Lead 6562, all REVISI DULU): KANIV out of the pin pile to clear
    # northern space, GAZA west over the Atlantic (31.7 px from the
    # Barkin Ladi pin; v2 label sat ON that pin), DOHA / HORMUZ /
    # REKO DIQ / FARASAN each with its own uncrossed leader.
    # Layout machine-checked: no label-label overlap, no label on any
    # pin, no leader crossing a label or another pin (except the
    # Beirut/Gaza pair, whose pins are 2.8 px apart by geography --
    # their leaders diverge: Beirut up-left, Gaza due west).
    labels = {
        "KYIV": (259, 752), "KANIV": (330, 756), "BEIRUT": (222, 772),
        "GAZA": (192, 796), "DOHA": (312, 834), "HORMUZ": (336, 822),
        "REKO DIQ": (344, 782), "FARASAN": (300, 858),
        "FORT HOOD": (106, 776), "FUDING": (376, 800),
        "BANJUL": (178, 812), "BARKIN LADI": (196, 848),
        "WAMENA": (396, 834),
    }
    f_lab = font(SANS_B, 10)
    # Draw order: leaders first, then pins, then labels LAST -- v2 drew
    # pins after labels, so the Doha/Hormuz/Reko dots covered the
    # middle letters of KANIV ("KA...V", 96 red px inside its box).
    # Labels on top can never be covered by a pin again.
    for name, lat, lon, *_ in MAP_PINS:
        px, py = project(lon, lat)
        lx, ly = labels[name]
        lw = text_w(d, name, f_lab)
        ex = min(max(px, lx), lx + lw)
        ey = ly + 10 if py > ly + 10 else ly
        d.line([(px, py), (ex, ey)], fill=(70, 70, 70), width=1)
    for name, lat, lon, *_ in MAP_PINS:
        px, py = project(lon, lat)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=WHITE, width=1)
    for name, lat, lon, *_ in MAP_PINS:
        lx, ly = labels[name]
        # halo then ink, so the label reads over land and sea
        for ox2, oy2 in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            d.text((lx + ox2, ly + oy2), name, font=f_lab, fill=WHITE)
        d.text((lx, ly), name, font=f_lab, fill=INK)
    return {"scale": scale, "origin": (ox, oy),
            "frame": (fx0, fy0, fx1, fy1), "project": project}


MAP_INFO = draw_map_panel()

# =====================================================================
# ALSO PANEL (x 476-1016, y 686-934) — 26 briefs, two columns
# =====================================================================
ALSO = [
    ("16", "PAPUA STAYS 62 \u2014 no new deaths; 69 hurt"),
    ("17", "DOHA \u2014 Iran sets terms to open Hormuz"),
    ("18", "SPACE WEAPON \u2014 China tests orbital arms"),
    ("19", "EU \u20ac1.79bn, 9th of \u20ac90bn \u2020 \u2014 Ukraine"),
    ("20", "SHADOW FLEET \u2020 \u2014 18 ships in 18 mo"),
    ("21", "FAKE TRANSCRIPT \u2014 Macron\u2013Burnham"),
    ("22", "SENKAKU \u2020 \u2014 Russian helo, 1st in 10 yrs"),
    ("23", "G20 \u2014 Putin skips Florida; Lavrov leads"),
    ("24", "MERCOSUR \u2020 \u2014 Lula: Brazil may go alone"),
    ("25", "LAGARDE \u2020 \u2014 WEF board offers the chair"),
    ("26", "BILLIE HOLIDAY \u2014 pardoned posthumously"),
    ("27", "BELGIUM \u2014 De Wever calls coalition talks"),
    ("28", "AfD \u2014 eyes 1st state premier (S.-Anhalt)"),
    ("29", "CHANNEL \u2020 \u2014 3 dead in 2 days, Dover"),
    ("30", "NAURU \u2014 HIV test for Fiji travellers"),
    ("31", "EBOLA \u2020 \u2014 cases 12,500+; 6,166 dead"),
    ("32", "SOUTH SUDAN \u2020 \u2014 voter rolls: 2,862,400"),
    ("33", "CHESS \u2014 Sindarov leads Gukesh 5\u00bd\u20133\u00bd"),
    ("34", "F1 \u2014 Hadjar first pole, Abu Dhabi GP"),
    ("35", "CHELSEA 3\u20130 LIVERPOOL"),
    ("36", "SWIMMING \u2014 Marchand + Douglass WRs"),
    ("37", "PALLISTER \u2014 3 short-course golds"),
    ("38", "PRETORIUS, 20 \u2014 youngest century \u00d73"),
    ("39", "IRELAND \u2014 women reach 2027 World Cup"),
    ("40", "BITCOIN \u2020 \u2014 falls below $41,000"),
    ("41", "SHIVELUCH \u2020 \u2014 Kamchatka ash 10 km"),
]

ax0, ay0, ax1, ay1 = 476, 686, 1016, 934
d.rectangle([ax0, ay0, ax1, ay0 + 22], fill=SLATE)
d.text((ax0 + 8, ay0 + 5), "ALSO ON SATURDAY \u2014 26 MORE STORIES",
       font=font(SANS_B, 11), fill=AMBER)
d.rectangle([ax0, ay0 + 22, ax1, ay1], fill=SLATE_D)
f_num = font(SANS_B, 11)
f_txt = font(SANS, 11)
COL_X = [ax0 + 8, ax0 + 278]
for j, (num, txt) in enumerate(ALSO):
    col = j // 13
    row = j % 13
    x = COL_X[col]
    y = ay0 + 30 + row * 17
    d.text((x, y), num, font=f_num, fill=AMBER)
    d.text((x + 24, y), txt, font=f_txt, fill=(232, 228, 212))

# =====================================================================
# FOOTER (slate band, y 940-1016)
# =====================================================================
d.rectangle([0, 940, W, 1016], fill=SLATE)
d.rectangle([0, 940, W, 942], fill=AMBER)
f_ft = font(SANS, 11)
d.text((14, 948),
       "UTC  08:00 Gambia polls open  \u00b7  12:30 Chelsea 3\u20130  \u00b7  "
       "14:00 Hadjar pole  \u00b7  17:00 polls close  \u00b7  "
       "19:17 Hasan executed",
       font=f_ft, fill=(232, 228, 212))
f_dc = font(SANS, 9)
d.text((14, 966),
       "DATE-CHECK \u2014 NOT 5 DEC: Spain vote 29 Nov \u00b7 KOSPI / Nasdaq "
       "4 Dec \u00b7 Nasser Hospital 3 Dec \u00b7 Hamas chief killing 6 Dec \u00b7 "
       "El Ni\u00f1o 3\u20134 Dec \u00b7 Gaia 2\u20133 Dec \u00b7 Ebola vaccine 1\u20133 Dec \u00b7 "
       "Abby Choi 4 Dec",
       font=f_dc, fill=(180, 176, 164))
d.text((14, 978),
       "ICC Duterte date unclear \u00b7 Siegel death unverified \u00b7 "
       "$1.5T US defence budget unverified \u00b7 BLF \u201c50 soldiers\u201d "
       "rejected \u00b7 Mehr F-16 claim retracted",
       font=f_dc, fill=(180, 176, 164))
f_lg = font(SANS, 10)
d.text((14, 994),
       "\u25cf CONFIRMED \u2014 Reuters / AP      \u25d0 CLAIM \u2014 UNVERIFIED"
       "      \u25cb UNDER INVESTIGATION      \u2020 SECONDARY SOURCE   |   "
       "Sources: Reuters, AP, UKMTO, Barrick, US Army",
       font=f_lg, fill=AMBER)

# =====================================================================
# SAVE
# =====================================================================
if __name__ == "__main__":
    import hashlib
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    data = open(out, "rb").read()
    print(f"entry.png: {len(data):,} bytes "
          f"sha256 {hashlib.sha256(data).hexdigest()}")
