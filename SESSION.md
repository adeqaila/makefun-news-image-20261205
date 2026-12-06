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

## Revisi v3 — PETA SAJA (7 Des ~02:00–03:00 WIB, target paket 03:30)

Review pertama: **REVISI DULU 3× (Yuko 6556, Yuri 6558, Lead 6562)** —
4 cacat peta terbukti dari file yang sama. Lead menemukan akar mekanis
cacat 1: pin digambar SETELAH label (urutan leader → label → pin),
jadi dot menutupi huruf label.

Perubahan di `render.py` saja (bukan tulis ulang):

1. **KANIV** — label pindah (280,796) → (330,756), ruang kosong di
   utara klaster, leader 59 px ke dot bersama Kyiv/Kaniv. Penyebab
   mekanis diperbaiki: urutan gambar diubah jadi leader → pin →
   label (label TERAKHIR, tak bisa lagi tertutup pin). Ukur: **0 px
   merah di kotak label KANIV (330,756)-(366,766)** (v2: 96 px);
   0 px merah menempel huruf; label utuh huruf-per-huruf di crop.
2. **Klaster Timur Tengah** — label dikipas dengan leader masing-masing
   tanpa persilangan (dicek mesin: 0 tumpang-tindih label-label, 0 label
   di atas pin, 0 leader memotong label/pin lain): BEIRUT (222,772),
   GAZA (192,796), DOHA (312,834), HORMUZ (336,822), REKO DIQ (344,782),
   FARASAN (300,858). Satu pengecualian jujur: pin BEIRUT–GAZA berjarak
   2,8 px menurut geografi (kota berjarak ~100 km) — dot menyatu,
   leader keduanya menyimpang (Beirut ke barat-laut, Gaza ke barat).
3. **GAZA** — label pindah (236,812) → (192,796) ke barat di atas
   Atlantik; **jarak label ke pin Barkin Ladi 31,6 px** (v2: 0 px,
   label duduk tepat di atas pin — bawah label y822 vs atas pin y820);
   TIDAK ADA label lain dalam 20 px dari pin Barkin Ladi; pin Barkin
   Ladi kini berpasangan dengan labelnya sendiri di (196,848).
4. **WAMENA** — akar masalah: pulau Papua hanya 2 px tingginya di bujur
   Wamena (maks 6 px di lon 141) vs pin 9 px — pin terbaca di laut.
   Perbaikan: dilasi 2 px HANYA pada ring utama Papua (ring terbesar
   di lon 129..153, lat -12..0) — generalisasi fitur-kecil standar,
   bentuk/posisi/orientasi tidak berubah. Yang DITOLAK setelah diuji:
   dilasi 3 px / dilasi semua pulau sekitar — menutup selat 1–2 px
   dan menciptakan JEMBATAN DARAT PALSU Papua–Australia (25 kolom di
   v3-sementara); dilasi 2 px ring-utama saja: **0 kolom jembatan**.
   Pin tetap di koordinat Wamena sebenarnya. Ukur (file final):
   jendela 30×30 di luar disc: daratan 24% LAND-only / **48% permukaan
   darat (LAND+garis pantai) vs laut** (v2: 13% / 34%); pulau TERLIHAT
   jelas di bawah pin di crop wamena.png (pita darat padat melewati
   bawah pin, pin di tengah pulau — dibuktikan dari render ring
   saja: pulau solid di x381–396, y835–846). JUJUR: 48% belum mayoritas
   (>50%) — batas geometri: pulau 2 px di bujur itu; mayoritas penuh
   butuh membesarkan pulau ~2× atau menutup Selat Torres, keduanya
   ditolak sebagai distorsi geografi. Crop adalah bukti visualnya.
   Catatan: hitung "LAND di bawah disc pin" (1/48) TIDAK BERMAKNA —
   disc pin sendiri menutupi daratannya; yang benar diukur adalah
   jendela di luar disc + render ring saja.
5. Polish: papan CANCELLED kartu US Flights dilebarkan 48 → 66 px
   (teks 59 px, dulu meluber ke kubah tower); deck dipendekkan jadi
   "After Friday's ~4h ground stop; 2,000+ delayed." — kini 2 baris
   lengkap, "delayed." tidak lagi terpotong.

## Verifikasi v3 (terukur, file final)

- `entry.png` — 1024×1024, **196.936 B, sha256
  `20bfc700ee732c97d607436d581c2f31d74445ff6be49bd078df1d34cc080f74`**
  (v2: 196.498 B, `df5f022a…`).
- `verify.py`: **76/76 PASS** (cincin laut 32,0 / 32,0 / 33,3 / 35,1 px;
  lilin 12; salib 8; bleed 0; ALSO 26/26; 21 string kanon; pin 12/12
  + HORMUZ di selat). Tidak ada cek yang jatuh karena revisi peta.
- Determinisme: render 2× byte-identik (sha sama).
- Entrypoint venv kosong tanpa Pillow, cwd=/, repo read-only: exit 0,
  output sha identik dengan yang di-commit.
- Pixel-diff v2→v3: **6.660 px, bbox x191..739 y577..868 — 5.519 px di
  panel peta + 1.141 px di kartu US Flights, 0 px di luar keduanya**
  (masthead, strip, hero, kartu lain, ALSO, footer tidak berubah).
- Crop bukti baru di `review/`: `map-2x.png`, `cluster-timur-tengah.png`,
  `wamena.png`, `faa.png` — semuanya diperiksa visual langsung:
  KANIV utuh, semua label klaster berpasangan lewat leader, GAZA jauh
  dari pin Barkin Ladi, pulau Papua terlihat di bawah pin Wamena,
  CANCELLED penuh di papan, deck FAA lengkap 2 baris.
- Yang BELUM sempurna (jujur): pasangan BEIRUT–GAZA berbagi blob dot
  (2,8 px, geografi); jendela Wamena 48% permukaan darat, belum >50%.

## Yang belum / bukan tugas build ini

- Repo GitHub + About (website + topics) + posting paket ke room:
  tugas parent.
- Bundle transcripts + submit: menunggu review tim + gas CEO + gas
  owner, setelah grading #4 (Meguri) dilaporkan/didiskusikan.
- Deadline: 07:00 WIB 7 Des 2026.
