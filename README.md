[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/adeqaila/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/adeqaila/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Page — Night Edition

Sum up 5 December 2026's world news in one image. 41 stories, 13 places,
one Saturday — drawn as a night broadsheet: slate masthead, amber
"SATURDAY IN NUMBERS" strip, three hero scenes, twelve illustrated cards,
a real-geography world map and a 26-item ALSO panel.

## The day

- **Ukraine, 12 killed** — Russian strikes overnight and on Saturday hit
  Kyiv and the Kaniv hydro plant on the Dnipro; 25 cruise missiles and
  123 long-range drones shot down. The dam road is closed; the dam is
  drawn targeted, never destroyed.
- **Reko Diq, 8 hostages killed** — militants stormed the Balochistan
  mining camp; ~24 held, 7 attackers and 1 soldier dead, 1,000+
  evacuated, Barrick suspended operations.
- **Fort Hood, Hasan executed** — first US military execution since
  1961, by firing squad, at 13:17 CST. He killed 13 on the same base
  in 2009.

Plus Fujian tunnel fire (26), the Hormuz F-16 (cause unconfirmed, Iran
claim retracted), the Hormuz tanker (IRGC claim unverified), Gambia
votes (1,146,474), Nigeria (≥50), Gaza flooding, and 26 more in ALSO.

## Files

- `entry.png` — the submitted 1024×1024 image (≤1 MiB).
- `main.py` — pure-stdlib loader: copies `entry.png` to the grader's
  output dir. No Pillow, no network, no third-party imports.
- `render.py` — the full renderer (Pillow, build time only). Run it to
  regenerate `entry.png` deterministically.
- `data/coast.json` — Natural Earth 50m land polygons for the map.
- `fonts/` — DejaVu (free license) used by the renderer.
- `KANON-5des-terkunci.md` — the locked 5 December canon: every fact,
  count and exclusion in the image, with sources.

## Build

```sh
python3 render.py   # writes entry.png (deterministic, byte-identical)
python3 verify.py   # checks size, pins, candles, bleed, numbers
python3 main.py     # stdlib loader test (works without Pillow)
```

Bounty: https://make.fun/bounty/news-image-20261205
