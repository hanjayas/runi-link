<p align="center">
  <img src="docs/banner.png" alt="RUNI Link — Onet Arunika" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Android-7A9B76" alt="Android">
  <img src="https://img.shields.io/badge/offline-100%25-FFB347" alt="100% offline">
  <img src="https://img.shields.io/badge/iklan-tidak%20ada-FF7A66" alt="Tanpa iklan">
  <img src="https://img.shields.io/badge/lisensi-MIT-8B5E3C" alt="Lisensi MIT">
</p>

# RUNI Link — Onet Arunika

Game menghubungkan pasangan ubin (gaya Onet) berbahasa Indonesia, ditemani
**RUNI**, maskot Arunika, sebagai pemandu. Naik lantai setinggi-tingginya,
atau main santai di mode Bebas dengan tile pilihanmu sendiri.

**100% offline, tanpa akun, tanpa iklan, tanpa izin apa pun.** Semua kemajuan
tersimpan lokal di perangkat.

## Unduh

APK siap pasang ada di halaman
[Releases](https://github.com/hanjayas/runi-link/releases). Unduh file
`RUNI-Link-v1.8.apk`, lalu pasang di Android (landscape, layar penuh).

## Cuplikan layar

| Splash | Menu utama |
| --- | --- |
| ![Splash](docs/screenshots/1-splash.png) | ![Menu utama](docs/screenshots/2-menu.png) |
| **Mode Bebas** | **Gameplay** |
| ![Mode Bebas](docs/screenshots/3-mode-bebas.png) | ![Gameplay](docs/screenshots/4-gameplay.png) |

## Fitur

- **Mode Lantai** — menara tanpa akhir. Lantai 1 mulai 8×5, papan makin penuh
  sampai Lantai 12 full 16×9 memenuhi layar. Sesudah full, satu lantai punya
  beberapa **stage**: selesaikan papan pertama, lanjut papan berikutnya dengan
  sisa waktu yang sama. Waktu habis berarti perjalanan selesai dan kembali ke
  Lantai 1.
- **Tile mode Lantai selalu acak** — tema bergilir otomatis dari 24 tema tiap
  naik lantai, dan 24 varian dipilih acak dari 48 varian tema itu.
- **Mode Bebas** — pilih sendiri tile dari 24 tema dan ukuran papan
  (Kecil 8×5, Sedang 12×7, Besar 16×9), main santai satu papan.
- **Leaderboard lokal** — capaian terbaikmu tercatat lengkap dengan tanggal,
  lantai, stage, skor, dan tema, dengan paginasi 8 baris per halaman.
- **Resume** — keluar di tengah jalan tidak mengulang. Posisi, papan, skor,
  dan sisa waktu terakhir tersimpan dan bisa dilanjutkan dari menu.
- **Jaminan selalu bisa jalan** — papan awal selalu punya pasangan yang bisa
  dihubungkan; kalau di tengah main tidak ada jalur tersisa, papan diacak
  ulang gratis.
- **Petunjuk berdetak**, acak ulang, dan urungkan, masing-masing 3 kali per
  papan. Combo beruntun memberi poin bonus.
- **Pola geser ubin** berubah tiap lantai: jatuh ke bawah, naik, ke samping,
  berkumpul ke tengah, atau menyebar ke tepi.
- **Musik dan efek suara** dengan slider volume terpisah (musik 50%, efek
  100% secara bawaan), tersimpan di perangkat.
- **RUNI memandu** dengan enam pose dan komentar Bahasa Indonesia sepanjang
  permainan.
- **Cek Update** di Pengaturan membuka halaman rilis GitHub di browser,
  tanpa izin internet untuk aplikasinya.

## 24 tema ubin

Hewan · Buah · Sayur · Huruf & Angka (A–Z, 0–9, simbol) · Transportasi ·
Serangga · Hewan Air · Pakaian · Rambu · Makanan · Minuman · Alat Dapur ·
Alat Tukang · Bunga · Emoji · Profesi · Olahraga · Mahjong · Bendera
(48 negara) · Alat Musik · Sekolah · Elektronik · Mainan · Alam & Cuaca.

Setiap tema punya **48 varian** yang digenerate sebagai sheet berkotak-kotak
lalu dipotong mengikuti kotaknya, jadi tidak ada gambar yang terpotong tepi.

## Cara main

1. Ketuk dua ubin yang sama persis.
2. Keduanya terhubung kalau ada jalur kosong dengan maksimal 2 belokan;
   jalur boleh memutar lewat tepi papan.
3. Habiskan semua ubin sebelum waktu habis. Pasangan beruntun memberi combo.

## Teknologi

- Game ditulis sebagai satu halaman HTML/CSS/JavaScript (`src/index.html`),
  semua aset disematkan sebagai data URI sehingga benar-benar offline.
- APK adalah pembungkus WebView Android (landscape, layar penuh imersif,
  layar tetap menyala, tombol Back kembali ke menu), dibangun tanpa Gradle:
  `aapt2 → javac → d8 → zipalign → apksigner`.
- Aset ubin disimpan sebagai 24 sheet di `assets/sheets/` dan dipotong oleh
  `tools/extract_tiles.py`.

## Struktur proyek

```text
src/index.html          kode game (HTML/CSS/JS)
assets/sheets/          24 sheet ubin 8x6 berkotak-kotak
assets/runi/            pose RUNI pemandu
assets/bg.webp          latar desa matahari terbit
tools/extract_tiles.py  memotong sheet menjadi ubin
build-html.py           menyematkan aset ke HTML final
build.sh                membangun APK
app/                    pembungkus Android (manifest, Java, ikon)
docs/                   banner, ikon, cuplikan layar
```

## Membangun sendiri

Butuh Python 3 (Pillow, numpy, scipy), JDK 17, dan Android SDK
(platform android-35, build-tools 35.0.0).

```bash
python3 tools/extract_tiles.py   # potong sheet menjadi ubin
python3 build-html.py            # hasil: RUNI-Link-preview.html
./build.sh                       # hasil: dist/RUNI-Link-v1.8.apk
```

`RUNI-Link-preview.html` bisa langsung dibuka di browser untuk mencoba.
Musik latar bersifat opsional: taruh file MP3 di `assets/music.mp3` sebelum
build bila ingin ada musik; tanpa file itu game tetap jalan dengan efek
suara saja. Keystore tanda tangan dibuat otomatis saat build pertama dan
tidak pernah masuk repo (lihat `.gitignore`).

## Privasi

Tidak ada akun, tidak ada jaringan, tidak ada analitik, tidak ada izin
Android yang diminta. Skor, leaderboard, resume, dan pengaturan hanya
tersimpan lokal di perangkatmu.

## Lisensi

Kode berlisensi [MIT](LICENSE), Copyright (c) 2026 Arunika Group.
Nama dan maskot RUNI serta identitas Arunika tidak ikut dilisensikan.
Musik latar pada APK rilis tidak disertakan di repo ini.

---

Dibuat dengan ♥ oleh **Arunika Group**.
