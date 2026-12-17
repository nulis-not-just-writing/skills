#!/usr/bin/env python3
"""Uji deterministik untuk cek_kode_eksklusi.py. Tanpa jaringan, tanpa berkas sementara.

  Positif (Indonesia): protokol memasukkan desain satu lengan, tetapi kode F2 mengeluarkannya;
      F9 tidak terdaftar; F3 terdaftar sebagai "teks lengkap tidak diperoleh" tetapi dipakai
      untuk "kohort tumpang tindih"  -> tiga vonis.
  Negatif (Indonesia): protokol mensyaratkan pembanding, jadi kode F2 yang sama justru benar
      -> nol vonis.
  Regresi (Inggris): fixture hulu tetap memberi hasil yang sama lewat pembungkus ini.

Keluar 0 bila semua tahap sesuai harapan.
"""

import sys
from pathlib import Path

DI_SINI = Path(__file__).resolve().parent
sys.path.insert(0, str(DI_SINI.parent))

from cek_kode_eksklusi import modul_diperluas  # noqa: E402

mod = modul_diperluas()
HULU_FIX = DI_SINI.parent / "hulu" / "check_exclusion_code_validity_challenge" / "fixture"
FIX = DI_SINI / "fixture"


def vonis(protokol: Path, penyaringan: Path) -> set[str]:
    hasil = mod.analyze(str(protokol), [str(penyaringan)], None, None)
    return {f"{c['verdict']}:{c['code']}" for c in hasil["claims"]}


kasus = [
    ("positif Indonesia", FIX / "protokol_positif.md", FIX / "penyaringan_positif.tsv",
     {"CODE_CONTRADICTS_ELIGIBILITY:F2", "CODE_NOT_REGISTERED:F9", "CODE_RENUMBERED:F3"}),
    ("negatif Indonesia", FIX / "protokol_negatif.md", FIX / "penyaringan_negatif.tsv", set()),
    ("regresi positif Inggris", HULU_FIX / "protocol_positive.md", HULU_FIX / "screening_positive.tsv",
     {"CODE_CONTRADICTS_ELIGIBILITY:F2", "CODE_NOT_REGISTERED:F9", "CODE_RENUMBERED:F3"}),
    ("regresi negatif Inggris", HULU_FIX / "protocol_negative.md", HULU_FIX / "screening_negative.tsv", set()),
]

gagal = 0
for nama, prot, scr, harapan in kasus:
    didapat = vonis(prot, scr)
    if didapat == harapan:
        print(f"LULUS  {nama}: {sorted(didapat) or 'nol vonis'}")
    else:
        gagal += 1
        print(f"GAGAL  {nama}: harapan {sorted(harapan)}, didapat {sorted(didapat)}")

sys.exit(1 if gagal else 0)
