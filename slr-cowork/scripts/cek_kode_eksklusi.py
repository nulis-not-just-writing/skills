#!/usr/bin/env python3
"""Gerbang validitas reason code untuk protokol berbahasa Indonesia maupun Inggris.

Pembungkus atas `scripts/hulu/check_exclusion_code_validity.py` (MIT, salinan apa adanya dari
hulu). Detektor hulu hanya mengenali rumusan Inggris, sehingga pada protokol berbahasa
Indonesia dua dari tiga vonisnya diam:

  * CODE_CONTRADICTS_ELIGIBILITY tidak menyala karena frasa kelayakan ("dimasukkan",
    "memenuhi kriteria") dan sumbu desain ("satu lengan", "tanpa pembanding") tidak dikenali;
  * CODE_RENUMBERED tidak menyala karena kata umum Indonesia ("tidak", "ada", "yang")
    membuat dua makna kode yang berbeda tampak beririsan.

Pembungkus ini memuat modul hulu tanpa mengubah berkasnya, lalu memperluas pola-polanya
dengan padanan Indonesia. Pola Inggris tetap berlaku, jadi protokol campuran pun terbaca.
Argumen dan keluarannya sama persis dengan skrip hulu.

Pemakaian:
    python3 cek_kode_eksklusi.py --protocol outputs/kesepakatan_kerja.md \\
        --screening outputs/cascade/ta.tsv outputs/cascade/fulltext.tsv \\
        --strict --out outputs/exclusion_code_validity.json
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HULU = Path(__file__).resolve().parent / "hulu" / "check_exclusion_code_validity.py"


def muat_hulu():
    spec = importlib.util.spec_from_file_location("check_exclusion_code_validity", HULU)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod      # dataclass/annotation lookup butuh nama modul terdaftar
    spec.loader.exec_module(mod)
    return mod


_FLAG_SEBARIS = re.compile(r"^\(\?[aiLmsux]+\)")


def gabung(pola: re.Pattern, tambahan: str) -> re.Pattern:
    """Satukan pola hulu dengan padanan Indonesia. Flag sebaris seperti (?im) dipindah ke
    argumen flags, karena Python menolak flag global di tengah pola gabungan."""
    kiri = _FLAG_SEBARIS.sub("", pola.pattern)
    kanan = _FLAG_SEBARIS.sub("", tambahan)
    return re.compile(f"(?:{kiri})|(?:{kanan})", pola.flags | re.I)


ID_STOP = {
    "tidak", "ada", "yang", "dan", "atau", "dari", "untuk", "pada", "dengan", "dalam", "ini",
    "itu", "bukan", "tanpa", "studi", "data", "desain", "jenis", "teks", "lengkap", "artikel",
    "laporan", "sasaran", "sebagai", "oleh", "telah", "akan", "hanya", "dapat", "karena",
}

ID_ELIG_INCLUDE = (
    r"\b(?:dimasukkan|disertakan|diterima|diikutsertakan|memenuhi\s+(?:syarat|kriteria)|"
    r"layak\s+(?:dimasukkan|disertakan)|termasuk\s+(?:eligible|kriteria\s+inklusi))\b"
)
ID_ELIG_NEGATION = (
    r"\b(?:tidak\s+(?:dimasukkan|disertakan|diterima|memenuhi|eligible|layak)|"
    r"dikeluarkan|dieksklusi|bukan\s+eligible)\b"
)
ID_INCLUDE_HEADING = (
    r"^#{0,6}\s*\**\s*(?:[A-Z]\.\s*)?(?:kriteria\s+(?:inklusi|kelayakan|eligibility)|"
    r"jenis\s+studi(?:\s+yang\s+dimasukkan)?|desain\s+studi|studi\s+yang\s+(?:dimasukkan|eligible))\b"
)
ID_EXCLUDE_CUE = r"(?im)^.*\b(?:dikeluarkan|dieksklusi|kriteria\s+eksklusi|tidak\s+(?:memenuhi|eligible))"

ID_AXES = {
    "comparator design": {
        "exclusion": (
            r"tanpa\s+(?:kelompok\s+)?(?:pembanding|kontrol)|"
            r"tidak\s+ada\s+(?:kelompok\s+)?(?:pembanding|kontrol)|"
            r"bukan\s+(?:studi\s+)?komparatif|non-?komparatif|satu\s+lengan|serial\s+kasus"
        ),
        "inclusion": (
            r"satu\s+lengan|serial\s+kasus|non-?komparatif|tanpa\s+(?:kelompok\s+)?(?:pembanding|kontrol)|"
            r"pembanding\s+tidak\s+(?:wajib|diharuskan|disyaratkan)"
        ),
    },
    "randomisation": {
        "exclusion": (
            r"tidak\s+(?:di)?acak|non-?acak|bukan\s+(?:uji\s+)?(?:RCT|acak)|"
            r"studi\s+observasional\s+(?:di)?keluarkan"
        ),
        "inclusion": (
            r"studi\s+observasional|non-?acak|kuasi-?eksperimen|"
            r"studi\s+kohort\s+(?:eligible|dimasukkan|diterima|disertakan)"
        ),
    },
}


def perluas(mod) -> None:
    mod._STOP = set(mod._STOP) | ID_STOP
    mod.ELIG_INCLUDE_RE = gabung(mod.ELIG_INCLUDE_RE, ID_ELIG_INCLUDE)
    mod.ELIG_NEGATION_RE = gabung(mod.ELIG_NEGATION_RE, ID_ELIG_NEGATION)
    mod.INCLUDE_HEADING_RE = gabung(mod.INCLUDE_HEADING_RE, ID_INCLUDE_HEADING)
    mod.EXCLUDE_CUE_RE = gabung(mod.EXCLUDE_CUE_RE, ID_EXCLUDE_CUE)
    for axis in mod.AXES:
        tambahan = ID_AXES.get(axis["name"])
        if tambahan:
            axis["exclusion"] = gabung(axis["exclusion"], tambahan["exclusion"])
            axis["inclusion"] = gabung(axis["inclusion"], tambahan["inclusion"])


def modul_diperluas():
    mod = muat_hulu()
    perluas(mod)
    return mod


if __name__ == "__main__":
    sys.exit(modul_diperluas().main())
