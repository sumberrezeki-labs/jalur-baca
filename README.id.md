[English](README.md) | Bahasa Indonesia

# Jalur Baca

Tangga eskalasi jalur sah untuk membaca web oleh agen AI: API resmi
dulu, baca teks ringan, indeks pencari, browser bawaan, browser user
sendiri dengan pagar laju, takeover manusia — dan pernyataan tertutup
untuk situs yang menolak agen. Tanpa pengelakan verifikasi, tanpa
mengubah rute.

## Apa ini

`SKILL.id.md` di repo ini adalah skill agen yang siap pakai. Isinya
tangga tujuh anak tangga yang dinaiki agen setiap kali tugas membaca
atau riset web terhalang pagar situs — penolakan IP pusat data, fetch
gagal, batas laju, atau tantangan verifikasi bot seperti Cloudflare
Turnstile:

1. **Konektor/API resmi** — data lewat jalur resminya (OAuth/kunci
   milik user), bukan scraping.
2. **Baca teks ringan** — teks halaman plus data terstruktur
   (OpenGraph/JSON-LD/microdata), tanpa browser penuh.
3. **Indeks pencari & arsip web** — salinan terindeks, cache, dan
   arsip untuk halaman yang menolak kunjungan langsung.
4. **Browser cloud bawaan agen** — halaman dinamis, klik, formulir,
   dan login tersimpan milik agen. Anak tangga tertinggi yang boleh
   dicapai tugas latar dan tugas terjadwal.
5. **Browser perangkat user sendiri** — IP, perangkat, dan sesi asli
   user, dengan pagar laju wajib (volume manusiawi, patokan ±20
   halaman per tugas, tanpa scraping massal).
6. **Takeover manusia** — tantangan verifikasi diselesaikan user di
   browsernya sendiri, atau user membagikan isinya. Agen tidak pernah
   menyelesaikan atau mengakali verifikasi bot.
7. **Sumber alternatif setara, atau nyatakan tertutup** — situs yang
   menolak agen AI tidak diputar jalurnya; penolakannya adalah
   jawaban final.

Pagar keras: tanpa mengubah konfigurasi jaringan/proksi/DNS/rute,
tanpa pihak ketiga di jalur lalu lintas, tanpa alat pengakali
verifikasi, dan setiap penolakan atau 429 dari penyedia menghentikan
cakupan itu.

Tangga ini dipasangkan dengan **buku catatan per situs**
(`catatan-situs.md`): sebelum naik tangga, cek jalur mana yang sudah
terbukti untuk situs itu; sesudah setiap hasil, perbarui catatan.
Jalur yang gagal dua kali ditandai dan tidak dicoba ulang membabi
buta.

## Berkas

- `SKILL.md` — skill (Bahasa Inggris).
- `SKILL.id.md` — skill yang sama dalam Bahasa Indonesia.
- `catatan-situs.md` — buku catatan per situs, terisi entri yang
  terverifikasi dari pemakaian nyata (Desember 2026).
- `templates/catatan-situs.md` — template buku catatan kosong.
- `tools/periksa_catatan.py` — validator murni stdlib yang memeriksa
  berkas buku catatan: setiap entri wajib punya Situs, Jalur, Status
  (salah satu dari terbuka / terbuka sebagian / tertutup), Terakhir
  diverifikasi, dan Catatan.
- `tests/` — tes unit untuk validator.
- `NOTICE.md` — catatan asal-usul dan rancangan.

## Cara pasang

Salin `SKILL.id.md` (atau `SKILL.md`) ke direktori skill agenmu
dengan nama `jalur-baca`, bersama `catatan-situs.md`, atau jadikan
seluruh repo ini folder skill-nya. Tanpa dependensi, tidak ada yang
dijalankan saat pemasangan — skill ini berkas prosedur.

## Cara pakai

Periksa buku catatan:

```bash
python tools/periksa_catatan.py catatan-situs.md
# OK: 6 entri situs lengkap di catatan-situs.md
```

Jalankan tes:

```bash
python -m unittest discover -s tests -v
ruff check tools tests
ruff format --check tools tests
```

## Batas jujur

- Tangga ini menata akses yang **sah**; ia tidak menjanjikan semua
  situs bisa dibaca. Sebagian situs memang tertutup untuk agen, dan
  hasil akhir yang benar untuk situs itu adalah laporan tertutup.
- Anak tangga 5–6 bergantung pada kehadiran user; tanpa user, tangga
  efektif berhenti di anak tangga 4.
- Isi dari indeks/arsip bisa kedaluwarsa; tanggal tangkapan wajib
  dinyatakan untuk fakta yang berubah cepat.
- Validator memeriksa **kelengkapan** entri buku catatan, bukan
  kebenaran isinya — kebenaran datang dari benar-benar menaiki tangga
  dan mencatat hasilnya.

## Lisensi

Apache-2.0. Lihat `LICENSE`. Asal-usul rancangan ini — alternatif sah
atas skill pengakali verifikasi yang kami tolak — ada di `NOTICE.md`.
