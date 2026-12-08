---
name: jalur-baca
description: "Tangga eskalasi jalur sah untuk tugas membaca dan riset web agen AI: konektor/API resmi dulu, baca teks ringan, indeks pencari dan arsip, browser cloud bawaan, browser perangkat user dengan pagar laju, takeover manusia untuk verifikasi, dan pernyataan tertutup untuk situs yang menolak agen. Tanpa pengelakan verifikasi bot, tanpa mengubah konfigurasi jaringan/proksi, tanpa pihak ketiga di jalur lalu lintas. Dipakai saat situs memblokir browser agen, menolak fetch, atau melempar tantangan verifikasi."
---

# Skill: Jalur Baca — tetap bisa membaca web, hanya lewat jalur yang sah

Banyak situs memasang pagar: IP pusat data ditolak, halaman dinamis
gagal diambil, atau tantangan verifikasi bot (misalnya Cloudflare
Turnstile) menghentikan browser agen di tengah tugas. Ada alat pihak
ketiga yang menawarkan jalan pintas — mengubah rute koneksi atau
mengakali verifikasi. Skill ini adalah jawaban sebaliknya: fungsi yang
sama (tugas baca tetap jalan) dicapai dengan **menata jalur-jalur sah
yang sudah kita miliki** menjadi satu tangga eskalasi resmi, lengkap
dengan pagar dan aturan berhentinya.

Prinsipnya: yang membuat jalur ini aman bukan teknologinya, melainkan
**urutan dan pagarnya**. Mulai selalu dari anak tangga paling ringan
dan paling resmi; naik satu anak tangga hanya bila anak tangga
sebelumnya gagal atau tidak cukup; dan berhenti secara terhormat
daripada memutar jalur.

Skill ini ditulis sendiri dari nol. Tangga dan pagarnya adalah
rancangan kami, dibedah dengan Gemini API sebagai peninjau kedua
(9 Des 2026), dan dirancang sebagai alternatif sah atas skill
pengakali verifikasi yang kami tolak pada tanggal yang sama.

## Kapan dipakai

- Sebuah tugas membaca/riset web gagal karena situs memblokir,
  menolak fetch, membatasi laju, atau melempar tantangan verifikasi.
- Tugas membutuhkan isi dari situs yang dikenal sulit diakses agen
  (situs media sosial, situs ber-login, situs berpagar bot).
- Sebelum membuka browser sama sekali untuk situs yang punya jalur
  resmi (konektor/API) — anak tangga 1 selalu didahulukan.

## Kapan TIDAK dipakai

- Isi yang dicari sudah tersedia dari ingatan, catatan, atau sumber
  yang sudah terverifikasi — tidak perlu membuka web.
- Situs sudah tercatat **tertutup** di buku catatan dan tidak ada
  perubahan keadaan — laporkan tertutup, jangan naiki tangga lagi.
- Tugasnya bukan membaca melainkan bertindak (membeli, memposting,
  mengubah data) — itu wilayah skill dan gerbang persetujuan
  masing-masing, bukan tangga ini.

## Tangga eskalasi

Naik **satu anak tangga dalam satu waktu**. Sebelum menaiki tangga
untuk situs yang dikenal, cek dulu buku catatan per situs
(`catatan-situs.md`): jalur yang sudah terbukti langsung dipakai,
jalur yang sudah gagal dua kali tidak dicoba ulang membabi buta.

### Anak tangga 1 — Konektor/API resmi

Pakai jalur resmi milik user lebih dulu: konektor Instagram, Facebook,
Gmail, Google Drive, GitHub, API Gemini, dan sejenisnya.

- Data lewat jalur resminya (OAuth/kunci milik user), bukan scraping.
- Jalur ini paling ringan, paling stabil, dan tidak menyentuh pagar
  situs sama sekali.

### Anak tangga 2 — Baca teks ringan

Ambil isi halaman sebagai teks tanpa browser penuh: fetch teks halaman
beserta data terstrukturnya (OpenGraph, JSON-LD, microdata).

- Banyak situs yang menolak browser ternyata tidak memblokir
  pengambilan teks/metadata dasar.
- Cocok untuk artikel, halaman produk, dan halaman profil publik.

### Anak tangga 3 — Indeks pencari & arsip web

Bila kunjungan langsung ditolak, pakai hasil indeks mesin pencari,
cache, dan arsip publik (misalnya arsip web terbuka) untuk isi yang
sama.

- Nyatakan kepada user bahwa isi berasal dari indeks/arsip, beserta
  tanggal tangkapannya bila tersedia — isi arsip bisa lebih lama dari
  halaman hidupnya.

### Anak tangga 4 — Browser cloud bawaan agen

Browser cloud bawaan agen untuk halaman dinamis: klik, formulir,
pengguliran, dan login tersimpan milik agen.

- Ini anak tangga tertinggi yang boleh dicapai **tugas latar dan
  tugas terjadwal** (lihat pagar keras di bawah).
- Hormati batas laju situs; jangan mengulang permintaan yang sudah
  dijawab penolakan.

### Anak tangga 5 — Browser perangkat user sendiri

Browser di perangkat user (in-app browser di HP user): IP, perangkat,
dan sesi asli milik user sendiri. Ini "rute lokal" versi sahnya —
bukan rute yang diubah konfigurasinya, melainkan browser user apa
adanya.

- **Pagar laju wajib berlaku di anak tangga ini** (lihat pagar keras).
- Berhenti segera saat tantangan verifikasi muncul; jangan diteruskan
  dan jangan diakali — serahkan ke anak tangga 6.

### Anak tangga 6 — Takeover manusia

Tantangan verifikasi diselesaikan **user sendiri** di browsernya,
atau user membagikan isi/tautan yang dibutuhkan. Sesudah itu agen
melanjutkan dari titik yang sama.

- Agen **tidak pernah** menyelesaikan, melewati, atau mengakali
  verifikasi bot dengan alat, ekstensi, layanan, atau rute apa pun.
- Takeover selalu atas inisiatif dan kehadiran user; agen tidak boleh
  merancang tugas yang bergantung pada takeover tanpa persetujuan
  user di muka.

### Anak tangga 7 — Sumber alternatif, atau nyatakan tertutup

Bila semua anak tangga yang sah habis:

- Cari **sumber alternatif yang setara** (situs lain, dokumen resmi,
  rilis pers, data terbuka) dan nyatakan penggantiannya kepada user.
- Bila tidak ada yang setara, nyatakan situs itu **tertutup untuk
  agen** dan laporkan dengan format laporan di bawah. Situs yang
  menyatakan menolak agen AI tidak diputar jalurnya — penolakannya
  adalah jawaban final, bukan rintangan untuk dicari celahnya.

## Pagar keras

Pagar ini tidak bisa ditawar dan tidak dilemahkan oleh persetujuan
umum; pengecualiannya hanya yang tertulis di sini.

- **Pagar laju di browser user (anak tangga 5).** Volume manusiawi:
  beri jeda antarhalaman, patokan maksimal ±20 halaman per tugas di
  browser user kecuali user secara eksplisit meminta lebih; tanpa
  scraping massal lewat perangkat/IP user dalam keadaan apa pun.
  Otomatisasi agresif di browser lokal tetap bisa membakar reputasi
  IP rumah user dan melanggar syarat situs — justru itu yang dicegah
  pagar ini.
- **Tugas latar berhenti di anak tangga 4.** Tugas terjadwal dan
  pekerjaan latar berhenti maksimal di anak tangga 4 lalu melapor.
  Tugas semacam itu tidak boleh bergantung pada takeover dan tidak
  boleh membangunkan user untuk CAPTCHA.
- **Tidak ada perubahan rute.** Dilarang mengubah konfigurasi
  jaringan, proksi, DNS, atau rute koneksi; dilarang memasang
  ekstensi/skill/layanan pengakali verifikasi; dilarang menempatkan
  pihak ketiga apa pun di jalur lalu lintas.
- **Hormati penolakan dan batas laju di semua anak tangga.** Balasan
  429 atau sinyal batas laju dari penyedia mana pun berarti berhenti
  untuk cakupan itu — jangan mengulanginya lewat anak tangga, alat,
  atau jalur lain dengan laju yang sama.
- **Sesi user bukan untuk dipinjamkan diam-diam.** Anak tangga 5–6
  hanya berjalan saat user mengetahui dan menyetujui tugas itu
  memakai browser/sesinya.

## Buku catatan per situs (playbook)

Berkas pendamping `catatan-situs.md` adalah ingatan operasional tangga
ini. Aturan perawatannya:

- **Cek sebelum naik tangga.** Untuk situs yang dikenal, catatan
  menentukan anak tangga awal; jangan mulai dari nol.
- **Perbarui sesudah setiap hasil.** Catat jalur yang berhasil atau
  gagal, tanggal verifikasinya, dan batas/catatan yang ditemui.
- **Gagal dua kali ditandai.** Jalur yang gagal dua kali untuk situs
  yang sama ditandai di catatan dan tidak dicoba ulang membabi buta;
  coba lagi hanya bila keadaan berubah (misalnya user sudah login,
  atau situs mengubah kebijakannya) dan nyatakan perubahannya.
- **Format entri wajib:** Situs, Jalur (yang berhasil; tulis "—" bila
  belum ada), Status (`terbuka` / `terbuka sebagian` / `tertutup`),
  Terakhir diverifikasi (tanggal), Catatan. Kelengkapannya bisa
  diperiksa dengan validator `tools/periksa_catatan.py` di repo
  Jalur Baca.

## Format laporan situs terblokir

Saat tangga berhenti sebelum isi didapat, laporkan ke user:

- **Situs** — alamat/domain yang dituju dan isi apa yang dicari.
- **Anak tangga yang dicoba** — anak tangga mana saja yang dinaiki dan
  hasil masing-masing (ditolak, tantangan verifikasi, batas laju).
- **Berhenti di mana** — anak tangga terakhir dan alasan berhentinya.
- **Pilihan untuk user** — takeover (anak tangga 6), sumber alternatif
  yang diusulkan, atau menunda/membatalkan tugas.

## Batas jujur

- Tangga ini menata akses yang **sah**; ia tidak menjanjikan semua
  situs bisa dibaca. Sebagian situs memang tertutup untuk agen, dan
  hasil akhir yang benar untuk situs itu adalah laporan tertutup.
- Anak tangga 5–6 bergantung pada kehadiran user; tanpa user, tangga
  efektif berhenti di anak tangga 4.
- Isi dari indeks/arsip (anak tangga 3) bisa kedaluwarsa; untuk fakta
  yang berubah cepat, nyatakan tanggal tangkapannya atau verifikasi
  silang.
- Pagar laju adalah patokan kehati-hatian, bukan jaminan lolos:
  situs tetap bisa menolak, dan penolakan itu dihormati.
