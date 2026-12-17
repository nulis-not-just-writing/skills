#!/usr/bin/env python3
"""
Deteksi redundansi antar-section dan ketergantungan antar-section — penopang dimensi 1 dan 6.

MENGAPA INI ADA
Dua cacat lolos dari kedua skill dalam rantai ini, dan keduanya baru tertangkap mata
manusia setelah naskah dianggap siap kirim.

  1. RUJUKAN SILANG BERLEBIHAN. `ai-stylometry-flags.md` §3 menyebut over-signposting
     sebagai penanda, lalu menunjuk `coherence.md` untuk batasannya. Tetapi
     `coherence.md` §3 justru menganjurkan "kalimat transisi pembuka section yang
     merujuk section sebelumnya" sebagai hal baik, dan tidak pernah menetapkan batas
     atas. Rujukan itu melingkar, dan naskah bisa memuat belasan "lihat Section N"
     tanpa satu pun gerbang menyala.

  2. REDUNDANSI TINGKAT ARGUMEN. Dimensi 1 mengurus "frasa repetitif"; itu tingkat
     kata. `coherence.md` memeriksa rantai gap->RQ->bukti LENGKAP, bukan bahwa rantai
     itu tidak diucapkan dua kali. Argumen yang sama dinyatakan penuh di Methods lalu
     diulang penuh di Results jatuh persis di antara keduanya.

APA YANG DIPERIKSA, DAN MENGAPA BEGITU
  * RUJUKAN_MAJU. Section yang merujuk section SESUDAHNYA. Ini satu-satunya arah
    rujukan yang tak ambigu salahnya: Methods yang harus menunjuk Results untuk
    membenarkan keputusannya sendiri berarti Methods tidak berdiri sendiri. Rujukan
    mundur ("seperti dilaporkan di atas") tidak dihakimi — itu navigasi wajar.
  * FRASA_LINTAS_SECTION. Rangkaian >= --ngram kata yang muncul di lebih dari satu
    section. Pengulangan DI DALAM satu section sering disengaja (frasa tematik yang
    diulang untuk penekanan) dan karena itu tidak dihakimi; pengulangan ANTAR-section
    hampir selalu berarti satu argumen ditulis dua kali. Abstract dikecualikan --
    abstrak memang wajib menyatakan ulang temuan.
  * ANGKA_RESULTS_DI_DISCUSSION. Angka desimal yang sama muncul di Results dan
    Discussion. Abstract dikecualikan: abstrak memang wajib menyatakan ulang temuan.

AMBANG DAN ASALNYA (baca sebelum mengubah angkanya)
  --ngram 8   Bukan dari korpus mana pun. Delapan kata cukup panjang untuk melewati
      kebetulan idiomatik ("on the other hand", "in this study we") dan cukup pendek
      untuk menangkap satu klausa argumen. BELUM diuji pada korpus naskah Anda.
  Tidak ada ambang untuk jumlah rujukan silang. Skrip melaporkan kepadatannya tetapi
      hanya memvonis arah majunya, karena batas atas yang jujur tidak diketahui dan
      mengarangnya lebih buruk daripada diam.

Vonis:
  RUJUKAN_MAJU              (Mayor) section menunjuk section sesudahnya untuk
                                    membenarkan dirinya; section itu tidak berdiri sendiri.
  FRASA_LINTAS_SECTION      (Minor) klausa yang sama muncul di dua section.
  ANGKA_RESULTS_DI_DISCUSSION (Minor) Discussion melaporkan ulang angka Results alih-alih
                                    menafsirkannya.

Pemakaian:
    python cek-redundansi-section.py NASKAH.md
    python cek-redundansi-section.py NASKAH.tex --json --strict
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Baris yang panjang atau isinya tidak mengatakan apa pun tentang prosa.
LEWATI = re.compile(r"^\s*(\||>|@@|!\[|```|\\begin|\\end|https?://)")
KATA = re.compile(r"[A-Za-z0-9'’-]+")
DESIMAL = re.compile(r"(?<![\w.])(-?\d*\.\d+|-?\.\d+)(?![\w])")
TAHUN = re.compile(r"\((?:[^()]*\b(?:19|20)\d{2}[a-z]?\b[^()]*)\)")
RUJUK = re.compile(r"\b(?:Sections?|Sec\.|Bagian)\s+(\d+(?:\.\d+)?)", re.I)

JUDUL_MD = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
JUDUL_TEX = re.compile(r"^\s*\\(?:sub)*section\*?\{(.+?)\}")


def baca(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        try:
            return subprocess.run(["pandoc", "-t", "markdown", str(path)],
                                  capture_output=True, text=True, check=True).stdout
        except (FileNotFoundError, subprocess.CalledProcessError):
            sys.exit("Error: .docx membutuhkan pandoc")
    return path.read_text(encoding="utf-8")


def pecah_section(teks: str) -> list[tuple[str, float, str]]:
    """-> [(judul, nomor efektif, isi prosa)] mengikuti urutan kemunculan.

    Nomor efektif dipakai untuk menilai ARAH rujukan. Bila judulnya sudah memuat
    nomor ("3.2 Participants"), itu yang dipakai. Bila tidak -- lazim di LaTeX,
    yang menomori section secara otomatis sehingga sumbernya hanya berisi
    \\section{Methods} -- nomor diturunkan dari urutan section tingkat atas.
    Tanpa ini pemeriksaan arah terlewat sepenuhnya pada berkas .tex.
    """
    baris = teks.split("\n")
    tanda: list[tuple[int, str, int]] = []
    for i, l in enumerate(baris):
        m = JUDUL_MD.match(l)
        if m:
            tanda.append((i, m.group(2).strip(), len(m.group(1))))
            continue
        m = JUDUL_TEX.match(l)
        if m:
            taraf = 1 + l.count("sub", 0, l.index("section"))
            tanda.append((i, m.group(1).strip(), taraf))
    if not tanda:
        return [("(seluruh naskah)", 0.0, " ".join(teks.split()))]

    taraf_atas = min(t for _, _, t in tanda)
    keluar, hitung_atas, sub_ke = [], 0, 0
    for k, (i, judul, taraf) in enumerate(tanda):
        j = tanda[k + 1][0] if k + 1 < len(tanda) else len(baris)
        isi = " ".join(" ".join(l.split()) for l in baris[i + 1:j] if l.strip() and not LEWATI.match(l))
        eksplisit = re.match(r"\s*(\d+(?:\.\d+)?)", judul)
        if eksplisit:
            no = float(eksplisit.group(1))
        else:
            if taraf == taraf_atas:
                hitung_atas += 1; sub_ke = 0
            else:
                sub_ke += 1
            no = hitung_atas + sub_ke / 100.0
        keluar.append((judul, no, isi))
    return keluar


def peran(judul: str) -> str | None:
    j = judul.lower()
    for kunci, nama in (("result", "Results"), ("hasil", "Results"),
                        ("discussion", "Discussion"), ("pembahasan", "Discussion"),
                        ("abstract", "Abstract"), ("abstrak", "Abstract")):
        if kunci in j:
            return nama
    return None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Deteksi redundansi antar-section dan rujukan maju — dimensi 1 dan 6.")
    ap.add_argument("path", help="Naskah (.tex/.md/.txt/.docx)")
    ap.add_argument("--ngram", type=int, default=8, help="panjang frasa yang dianggap berulang (default 8)")
    ap.add_argument("--json", action="store_true", help="cetak JSON ke stdout")
    ap.add_argument("--out", type=Path, help="tulis JSON ke berkas ini")
    ap.add_argument("--strict", action="store_true", help="exit 1 bila ada vonis")
    args = ap.parse_args(argv)

    path = Path(args.path)
    if not path.is_file():
        sys.exit(f"Error: {path} tidak ditemukan")

    sect = pecah_section(baca(path))
    vonis: list[dict] = []

    # --- 1. rujukan silang, dan arah majunya ---
    semua_rujuk = 0
    for judul, urut, isi in sect:
        asal = urut
        for m in RUJUK.finditer(isi):
            semua_rujuk += 1
            tuju = float(m.group(1))
            if asal is not None and tuju > asal:
                ctx = " ".join(isi[max(0, m.start() - 60):m.end() + 40].split())
                vonis.append({
                    "vonis": "RUJUKAN_MAJU", "tingkat": "Mayor",
                    "dari": judul, "ke": m.group(0),
                    "pesan": f"'{judul}' menunjuk '{m.group(0)}' yang datang sesudahnya: "
                             f"section ini tidak berdiri sendiri. ...{ctx}...",
                })

    # --- 2. frasa yang sama di lebih dari satu section ---
    # Abstract dikecualikan: abstrak memang wajib menyatakan ulang temuan, sama
    # seperti pada pemeriksaan angka di bawah. Sitasi dibuang lebih dulu: nama
    # penulis dan tahun yang sama tentu berulang, dan itu bukan redundansi argumen.
    kata_sec: dict[str, list[str]] = {}
    for judul, _, isi in sect:
        if peran(judul) == "Abstract":
            continue
        kata_sec[judul] = KATA.findall(TAHUN.sub(" ", isi).lower())

    # Untuk tiap pasangan section, cari rangkaian kata bersama TERPANJANG. Tanpa
    # penggabungan ini satu pengulangan dilaporkan berkali-kali sebagai n-gram
    # bertumpang-tindih, dan keluarannya jadi tak terbaca.
    def runs(a: list[str], b: list[str], n: int) -> list[str]:
        idx: dict[tuple, list[int]] = defaultdict(list)
        for i in range(len(b) - n + 1):
            idx[tuple(b[i:i + n])].append(i)
        keluar, i = [], 0
        while i <= len(a) - n:
            kunci = tuple(a[i:i + n])
            if kunci not in idx:
                i += 1
                continue
            terbaik = 0
            for j in idx[kunci]:
                k = n
                while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                    k += 1
                terbaik = max(terbaik, k)
            keluar.append(" ".join(a[i:i + terbaik]))
            i += terbaik
        return keluar

    judul_urut = list(kata_sec)
    lintas: dict[str, set[str]] = defaultdict(set)
    for x in range(len(judul_urut)):
        for y in range(x + 1, len(judul_urut)):
            ja, jb = judul_urut[x], judul_urut[y]
            for f in runs(kata_sec[ja], kata_sec[jb], args.ngram):
                lintas[f] |= {ja, jb}
    tersaring = [f for f in lintas if not any(f != g and f in g for g in lintas)]
    for f in sorted(tersaring, key=lambda z: -len(z.split()))[:12]:
        vonis.append({
            "vonis": "FRASA_LINTAS_SECTION", "tingkat": "Minor",
            "frasa": f, "section": sorted(lintas[f]),
            "pesan": '"' + f + '"\n    muncul di ' + "; ".join(sorted(lintas[f])),
        })

    # --- 3. angka Results yang dilaporkan ulang di Discussion ---
    per_peran: dict[str, set[str]] = defaultdict(set)
    for judul, _, isi in sect:
        p = peran(judul)
        if p:
            per_peran[p] |= set(DESIMAL.findall(TAHUN.sub(" ", isi)))
    ulang = sorted(per_peran.get("Results", set()) & per_peran.get("Discussion", set()))
    if ulang:
        vonis.append({
            "vonis": "ANGKA_RESULTS_DI_DISCUSSION", "tingkat": "Minor",
            "angka": ulang,
            "pesan": f"{len(ulang)} angka dilaporkan di Results lalu diulang di Discussion "
                     f"({', '.join(ulang[:8])}). Discussion menafsirkan, tidak melaporkan ulang.",
        })

    stat = {
        "jumlah_section": len(sect),
        "rujukan_silang": semua_rujuk,
        "rujukan_maju": sum(1 for v in vonis if v["vonis"] == "RUJUKAN_MAJU"),
        "frasa_lintas_section": len(tersaring),
    }
    hasil = {"berkas": str(path), "statistik": stat, "vonis": vonis}

    if args.json or args.out:
        teks = json.dumps(hasil, ensure_ascii=False, indent=2)
        if args.out: args.out.write_text(teks, encoding="utf-8")
        if args.json: print(teks)
    else:
        print(f"REDUNDANSI & KETERGANTUNGAN SECTION — {path.name}")
        print("=" * 62)
        print(f"  section terdeteksi ..... {stat['jumlah_section']}")
        print(f"  rujukan silang ......... {stat['rujukan_silang']}  "
              f"(dilaporkan, tidak dihakimi kecuali arahnya maju)")
        print(f"  di antaranya maju ...... {stat['rujukan_maju']}")
        print(f"  frasa lintas section ... {stat['frasa_lintas_section']}")
        if not vonis:
            print("\n  bersih: tidak ada rujukan maju, tidak ada klausa yang dipakai ulang antar-section")
        for v in vonis:
            print(f"\n  [{v['tingkat']}] {v['vonis']}\n    {v['pesan']}")
    return 1 if (args.strict and vonis) else 0


if __name__ == "__main__":
    sys.exit(main())
