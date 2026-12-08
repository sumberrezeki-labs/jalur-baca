# AGENTS.md — Konteks Proyek Jalur Baca

File konteks pendek untuk agen AI yang bekerja di repo ini (padanan
CLAUDE.md). Baca berkas ini sebelum mengubah apa pun.

## Ringkas

- **Jalur Baca** — skill tangga eskalasi jalur sah untuk tugas
  membaca/riset web agen AI: konektor/API resmi, baca teks ringan,
  indeks pencari & arsip, browser cloud bawaan, browser perangkat
  user dengan pagar laju, takeover manusia, pernyataan tertutup.
- Isi utama adalah dokumen prosedur (`SKILL.md` / `SKILL.id.md`) dan
  buku catatan per situs (`catatan-situs.md`); kode pendukung hanya
  validator buku catatan, Python stdlib murni, Python ≥3.10, lisensi
  Apache-2.0.

## Berkas kunci

- `SKILL.md` — skill versi Inggris; `SKILL.id.md` — versi Indonesia.
  Keduanya harus selalu setara isinya; ubah satu, ubah yang lain.
- `catatan-situs.md` — playbook terisi (entri terverifikasi pemakaian
  nyata); `templates/catatan-situs.md` — template kosongnya.
- `tools/periksa_catatan.py` — validator kelengkapan entri situs.
- `tests/test_periksa_catatan.py` — tes unittest untuk validator.

## Keputusan desain (jangan diubah tanpa persetujuan pemilik)

- Skill ini adalah alternatif SAH atas alat pengakali verifikasi:
  jangan pernah menambahkan langkah pengelakan verifikasi bot,
  perubahan konfigurasi jaringan/proksi/rute, atau pihak ketiga di
  jalur lalu lintas ke dalam tangga, dalam bentuk apa pun.
- Pagar keras (pagar laju browser user, plafon anak tangga 4 untuk
  tugas latar, aturan berhenti saat penolakan/429) adalah inti skill
  ini; jangan dilemahkan saat menyunting.
- Entri playbook hanya boleh diisi dari hasil pemakaian nyata yang
  terverifikasi, beserta tanggalnya — bukan dari klaim pihak ketiga.
- Validator hanya memeriksa kelengkapan field, bukan kebenaran isi.

## Perintah penting

```bash
python3 -m unittest discover -s tests -v   # semua tes harus hijau
ruff check tools tests && ruff format --check tools tests
python3 tools/periksa_catatan.py catatan-situs.md
python3 tools/periksa_catatan.py templates/catatan-situs.md
```

## Standar

- Ikuti standar kode rumah: PEP 8 + ruff, docstring Indonesia pada
  kode, tes hijau sebelum–sesudah perubahan.
- CI GitHub Actions menjalankan ruff + unittest pada setiap push/PR.
