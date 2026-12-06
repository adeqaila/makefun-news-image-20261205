# SESSION — News Image 5 Des, kandidat #5 "Night Edition" (rebuild)

Rebuild dari nol di `makefun-news-image-20261205-slot1-v2/` atas perintah
user 7 Des 00:45 WIB ("buat dari awal"). Folder lama TIDAK PERNAH disentuh
— semua file ditulis fresh dari spec/brief, kit + Natural Earth diunduh
fresh. Selesai ~01:05 WIB 7 Des 2026 (target paket review 02:30 WIB).

## Desain

Night Edition (keluarga ke-4): slate #232a35, kertas krem #f5efdd, amber
#d99a2b. Masthead serif "THE WORLD IN ONE PAGE", sub "SATURDAY 5 DECEMBER
2026". 41 cerita (3 hero + 12 kartu + 26 ALSO), strip "SATURDAY IN
NUMBERS", peta 13 pin, timeline UTC, footer date-check + legenda.

## File

- `entry.png` — 1024×1024, 196.498 B, sha256
  `df5f022ac63a23af570176bed31c72072f497cb33ae217d9d363c2e6f7d47b20`
- `render.py` (29.307 B, ditulis 4 chunk + 8 edit revisi) — renderer
  Pillow, build-time only.
- `main.py` (1.925 B) — loader pure-stdlib (os/shutil/struct/sys/pathlib),
  tanpa PIL; verifikasi header PNG + sha salinan.
- `verify.py` (8.941 B) — 76 cek independen, semua lolos.
- `README.md` — 3 badge live + link bounty. `LICENSE` — MIT.
- `KANON-5des-terkunci.md` — kanon lengkap + nudge pin Banjul/Beirut.
- `data/coast.json` — NE 50m land (1.636.166 B, 1.420 fitur).
- `fonts/` — DejaVu (free license). `kit-fresh/` — kit kompetisi fresh.
- `review/` — 10 crops bukti (hero, hero1, hero3, map-2x, also, strip,
  f16, nigeria, tanker, thumb-300).

## Verifikasi (terukur, bukan klaim)

- `verify.py`: **76/76 PASS** — ukuran ≤1 MiB; cincin laut 32,0 / 32,0 /
  33,3 / 35,1 px (≥25, target ≥30 ✓); lilin Ukraina = 12 (komponen
  piksel); salib Reko Diq = 8; bleed 0 px di 7 gap; ALSO 26/26 muat
  kolom; 21 string kanon hadir; pin 12/12 di darat + HORMUZ di selat.
- Determinisme: render 2× byte-identik (sha sama).
- Entrypoint venv kosong tanpa Pillow, cwd=/, repo read-only (chmod
  a-w): exit 0, output sha identik dengan yang di-commit.
- Kit check (`--worktree`): 4 pass (competition_open, snapshot,
  license_osi, entrypoint); FAIL transcripts_present — diharapkan,
  bundle dikerjakan saat submit; 5 cek at-submission menunggu repo
  GitHub (tugas parent).

## Cacat yang ditemukan & diperbaiki (semua sebelum lapor)

1. `hero_card` menimpa scene dengan fill → scene hero tak terlihat.
   Perbaiki: hanya outline + area teks.
2. Deck Fujian/Tanker terpotong (2 baris tak muat) → perpendek deck.
3. ALSO kolom kanan terpotong di tepi panel → perpendek 8 teks
   (20, 22, 23, 25, 30, 32, 34, 38, 39).
4. Pin Banjul/Beirut jatuh di air pada data 50m (tepat di garis pantai,
   0,03 px dari vertex darat) → nudge ~2 px ke darat (0,02°), dicatat
   di KANON; verify memakai toleransi 1 px untuk pin pesisir.
5. Geometri hero: scene 148 px membuat deck meluber → scene 140 px,
   area teks 238–330, headline 18 px.
6. Bug di `verify.py` sendiri (proyeksi pin + escape `\uXXXX` diukur
   sebagai 6 karakter) → diperbaiki, 76/76.

## Keputusan yang dicatat

- KYIV/KANIV berbagi satu dot (pin 1 px berjauhan) — sama seperti yang
  diterima untuk kandidat #3; label terpisah dengan leader line.
- Pin HORMUZ sengaja di perairan selat (sesuai kanon/audit tim).
- Thumbnail 300 px: masthead, strip, headline hero, bentuk peta
  terbaca; panel ALSO padat (26 item — sama seperti kandidat lain).

## Yang belum / bukan tugas build ini

- Repo GitHub + About (website + topics) + posting paket ke room:
  tugas parent.
- Bundle transcripts + submit: menunggu review tim + gas CEO + gas
  owner, setelah grading #4 (Meguri) dilaporkan/didiskusikan.
- Deadline: 07:00 WIB 7 Des 2026.
