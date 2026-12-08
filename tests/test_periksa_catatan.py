"""Tes unittest untuk validator buku catatan per situs Jalur Baca."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

AKAR_REPO = Path(__file__).resolve().parents[1]
JALUR_VALIDATOR = AKAR_REPO / "tools" / "periksa_catatan.py"
JALUR_TEMPLATE = AKAR_REPO / "templates" / "catatan-situs.md"
JALUR_PLAYBOOK = AKAR_REPO / "catatan-situs.md"

spesifikasi = importlib.util.spec_from_file_location("periksa_catatan", JALUR_VALIDATOR)
periksa_catatan = importlib.util.module_from_spec(spesifikasi)
spesifikasi.loader.exec_module(periksa_catatan)

ENTRI_LENGKAP = """## contoh.com

- **Situs:** contoh.com
- **Jalur:** Anak tangga 2 — baca teks ringan.
- **Status:** terbuka sebagian
- **Terakhir diverifikasi:** 2026-12-09
- **Catatan:** Fetch teks lolos; browser cloud ditolak.
"""


class TestPeriksaCatatan(unittest.TestCase):
    """Kasus uji untuk fungsi periksa pada validator."""

    def test_entri_lengkap_lolos(self) -> None:
        """Satu entri dengan semua field wajib tidak menghasilkan masalah."""
        self.assertEqual(periksa_catatan.periksa(ENTRI_LENGKAP), [])

    def test_dua_entri_lengkap_lolos(self) -> None:
        """Dua entri lengkap dalam satu berkas sama-sama lolos."""
        teks = ENTRI_LENGKAP + "\n" + ENTRI_LENGKAP.replace("contoh", "kedua")
        self.assertEqual(periksa_catatan.periksa(teks), [])

    def test_semua_status_sah_lolos(self) -> None:
        """Ketiga nilai Status yang sah diterima validator."""
        for status in ("terbuka", "terbuka sebagian", "tertutup"):
            teks = ENTRI_LENGKAP.replace("terbuka sebagian", status)
            self.assertEqual(periksa_catatan.periksa(teks), [])

    def test_field_hilang_gagal(self) -> None:
        """Entri tanpa field Jalur harus dilaporkan sebagai masalah."""
        teks = ENTRI_LENGKAP.replace("- **Jalur:**", "- **Rute:**")
        masalah = periksa_catatan.periksa(teks)
        self.assertTrue(any("Jalur" in butir for butir in masalah))

    def test_field_kosong_gagal(self) -> None:
        """Field yang ada tetapi kosong tetap dihitung masalah."""
        teks = ENTRI_LENGKAP.replace("**Catatan:** Fetch", "**Catatan:**")
        teks = teks.replace(" teks lolos; browser cloud ditolak.", "")
        masalah = periksa_catatan.periksa(teks)
        self.assertTrue(any("Catatan" in butir for butir in masalah))

    def test_status_tidak_sah_gagal(self) -> None:
        """Nilai Status di luar daftar yang sah harus gagal."""
        teks = ENTRI_LENGKAP.replace("terbuka sebagian", "kadang bisa")
        masalah = periksa_catatan.periksa(teks)
        self.assertTrue(any("Status" in butir for butir in masalah))

    def test_tanpa_entri_gagal(self) -> None:
        """Berkas tanpa heading level 2 tidak punya entri yang sah."""
        masalah = periksa_catatan.periksa("# Judul saja\n\nTanpa entri.\n")
        self.assertEqual(len(masalah), 1)

    def test_template_lolos(self) -> None:
        """Berkas template bawaan repo harus lolos validator."""
        teks = JALUR_TEMPLATE.read_text(encoding="utf-8")
        self.assertEqual(periksa_catatan.periksa(teks), [])

    def test_playbook_terisi_lolos(self) -> None:
        """Buku catatan terisi di akar repo harus lolos validator."""
        teks = JALUR_PLAYBOOK.read_text(encoding="utf-8")
        self.assertEqual(periksa_catatan.periksa(teks), [])


if __name__ == "__main__":
    unittest.main()
