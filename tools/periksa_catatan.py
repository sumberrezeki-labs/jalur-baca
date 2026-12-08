"""Validator buku catatan per situs untuk skill Jalur Baca.

Memeriksa berkas markdown catatan situs: setiap entri situs (dipisah
heading level 2) wajib memiliki field Situs, Jalur, Status, Terakhir
diverifikasi, dan Catatan. Nilai Status harus salah satu dari
"terbuka", "terbuka sebagian", atau "tertutup".

Pemakaian:
    python tools/periksa_catatan.py <berkas-catatan.md>

Kode keluar 0 bila semua entri lengkap dan sah, 1 bila ada masalah,
2 bila berkas tidak bisa dibaca.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FIELD_WAJIB = (
    "Situs",
    "Jalur",
    "Status",
    "Terakhir diverifikasi",
    "Catatan",
)

STATUS_SAH = ("terbuka", "terbuka sebagian", "tertutup")

POLA_HEADING = re.compile(r"^##\s+(.+?)\s*$")
POLA_FIELD = re.compile(r"^\s*(?:[-*]\s*)?([A-Za-z ]+?)\s*:\s*(.*?)\s*$")


def pisah_entri(teks: str) -> list[tuple[str, list[str]]]:
    """Pisahkan teks markdown menjadi entri berdasarkan heading level 2.

    Mengembalikan daftar pasangan (judul entri, baris-baris isi entri).
    Teks sebelum heading level 2 pertama diabaikan.
    """
    entri: list[tuple[str, list[str]]] = []
    judul_saat_ini: str | None = None
    baris_saat_ini: list[str] = []
    for baris in teks.splitlines():
        cocok = POLA_HEADING.match(baris)
        if cocok and not baris.startswith("###"):
            if judul_saat_ini is not None:
                entri.append((judul_saat_ini, baris_saat_ini))
            judul_saat_ini = cocok.group(1)
            baris_saat_ini = []
        elif judul_saat_ini is not None:
            baris_saat_ini.append(baris)
    if judul_saat_ini is not None:
        entri.append((judul_saat_ini, baris_saat_ini))
    return entri


def ambil_field(baris_baris: list[str]) -> dict[str, str]:
    """Ambil pasangan nama field dan nilainya dari baris isi satu entri."""
    hasil: dict[str, str] = {}
    for baris in baris_baris:
        cocok = POLA_FIELD.match(baris.replace("**", ""))
        if cocok:
            nama = cocok.group(1).strip()
            if nama in FIELD_WAJIB and nama not in hasil:
                hasil[nama] = cocok.group(2).strip()
    return hasil


def periksa(teks: str) -> list[str]:
    """Periksa teks catatan situs dan kembalikan daftar masalah."""
    masalah: list[str] = []
    entri = pisah_entri(teks)
    if not entri:
        return ["tidak ada entri situs (heading level 2) yang ditemukan"]
    for judul, baris_baris in entri:
        field = ambil_field(baris_baris)
        for nama in FIELD_WAJIB:
            if nama not in field or not field[nama]:
                masalah.append(f"entri '{judul}': field '{nama}' hilang/kosong")
        nilai_status = field.get("Status", "")
        if nilai_status and nilai_status.lower() not in STATUS_SAH:
            masalah.append(
                f"entri '{judul}': field 'Status' harus salah satu dari "
                f"{', '.join(STATUS_SAH)}; isi saat ini: '{nilai_status}'"
            )
    return masalah


def main(argv: list[str]) -> int:
    """Jalankan validator dari baris perintah."""
    if len(argv) != 2:
        print("pemakaian: python tools/periksa_catatan.py <berkas-catatan.md>")
        return 2
    jalur = Path(argv[1])
    try:
        teks = jalur.read_text(encoding="utf-8")
    except OSError as galat:
        print(f"tidak bisa membaca {jalur}: {galat}")
        return 2
    masalah = periksa(teks)
    if masalah:
        print(f"GAGAL: {len(masalah)} masalah di {jalur}:")
        for butir in masalah:
            print(f"- {butir}")
        return 1
    jumlah = len(pisah_entri(teks))
    print(f"OK: {jumlah} entri situs lengkap di {jalur}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
