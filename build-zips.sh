#!/usr/bin/env bash
# Bangun ulang zip siap pasang dari sumber di repo ini.
#
# Nama berkasnya memuat versi (mis. nulis-1.3.0.zip) supaya sebuah zip tidak
# pernah "basi": versi baru menghasilkan berkas baru, bukan menimpa yang lama.
# Jalankan setiap kali versi skill dinaikkan, lalu commit hasilnya.
#
#   ./build-zips.sh          bangun semua
#   ./build-zips.sh nulis    bangun satu

set -euo pipefail
cd "$(dirname "$0")"
SKILLS=(nulis polish-manuscript submit revisi slr-cowork visualisasi-data)
[ $# -gt 0 ] && SKILLS=("$@")

command -v zip >/dev/null || { echo "zip tidak ada di PATH"; exit 1; }
mkdir -p dist

for s in "${SKILLS[@]}"; do
  [ -f "$s/SKILL.md" ] || { echo "  ✗ $s: SKILL.md tidak ada"; exit 1; }

  v=$(awk '/^metadata:/{f=1} f&&/^  version:/{print $2; exit}' "$s/SKILL.md")
  [ -n "$v" ] || { echo "  ✗ $s: versi tidak terbaca dari frontmatter"; exit 1; }

  # buang zip versi lama untuk skill ini supaya dist/ tidak menumpuk
  rm -f "dist/$s"-*.zip
  out="dist/$s-$v.zip"

  find "$s" -name '.DS_Store' -delete 2>/dev/null || true
  find "$s" -name '__pycache__' -type d -exec rm -rf {} + 2>/dev/null || true
  zip -r -q -X "$out" "$s" -x "*/.DS_Store" "*/__pycache__/*" "*.pyc"

  # gerbang: NOTICE wajib ikut BILA skill itu memang membawa karya pihak ketiga,
  # sampah wajib nol.
  #
  # Kewajiban atribusi mengikuti apa yang dibawa, bukan diberlakukan rata. Skill
  # yang seluruhnya karya sendiri tidak perlu NOTICE kosong yang hanya mengatakan
  # "tidak ada apa-apa di sini", dan bila suatu saat ia mulai membawa sesuatu,
  # namanya ditambahkan ke daftar ini supaya gerbangnya kembali menjaga.
  # Daftar isi diambil SEKALI ke variabel; `grep -q` di dalam pipeline akan
  # membuat `unzip` kena SIGPIPE dan `pipefail` salah membacanya sebagai gagal.
  listing=$(unzip -l "$out")

  case " nulis polish-manuscript submit revisi slr-cowork " in
    *" $s "*)
      case "$listing" in
        *"$s/NOTICE.md"*) ;;
        *) echo "  ✗ $out: NOTICE.md tidak ikut; $s membawa karya pihak ketiga"; exit 1 ;;
      esac
      ;;
  esac

  j=$(printf '%s\n' "$listing" | grep -cE '\.DS_Store|__MACOSX|__pycache__|\.pyc' || true)
  [ "$j" = "0" ] || { echo "  ✗ $out: $j berkas sampah ikut"; exit 1; }

  n=$(printf '%s\n' "$listing" | tail -1 | awk '{print $2}')
  printf "  ✓ %-32s v%-8s %2s berkas  %s\n" "$(basename "$out")" "$v" "$n" "$(du -h "$out" | cut -f1)"
done

# ── Gerbang: halaman docs harus menyebut versi yang sama ──────────────────
# Versi pernah dinaikkan di SKILL.md + dist/ tanpa menyentuh docs/, sehingga
# tautan unduh di dokumentasi menunjuk zip yang sudah tidak ada dan menjawab 404.
# Angka di dokumentasi tidak boleh jadi salinan manual yang bisa basi diam-diam.
echo
gagal=0
for s in "${SKILLS[@]}"; do
  v=$(grep -m1 '^  version:' "$s/SKILL.md" | awk '{print $2}')
  for doc in "docs/$s.md" "docs/id/$s.md" README.md README.id.md; do
    [ -f "$doc" ] || { echo "  ✗ $doc tidak ada"; gagal=1; continue; }
    # README menautkan zip tanpa menulis "**vX.Y.Z**"; halaman docs menulis keduanya.
    case "$doc" in
      README*) ;;
      *)
        dv=$(grep -m1 -oE '\*\*v[0-9]+\.[0-9]+\.[0-9]+\*\*' "$doc" | tr -d '*v')
        if [ "$dv" != "$v" ]; then
          echo "  ✗ $doc menyebut v$dv, SKILL.md v$v"
          gagal=1
        fi
        ;;
    esac
    # tautan unduhnya harus menunjuk zip yang benar-benar ada
    if ! grep -q "dist/$s-$v.zip" "$doc"; then
      echo "  ✗ $doc tidak menautkan dist/$s-$v.zip"
      gagal=1
    fi
  done
done
if [ "$gagal" -ne 0 ]; then
  echo
  echo "  Dokumentasi tidak sinkron dengan versi skill, perbaiki sebelum commit."
  exit 1
fi
echo "  ✓ docs/, docs/id/, dan kedua README menautkan zip versi terkini"

# ── Gerbang: pasangan Inggris/Indonesia punya struktur bagian yang sama ──
# Paritas dihitung dari jumlah judul bagian (## dan ###) per pasangan. Menyunting
# satu sisi tanpa sisi lainnya pernah membuat kedua README berbeda isi.
gagal=0
for pair in README.md:README.id.md \
            docs/README.md:docs/id/README.md docs/Installation.md:docs/id/Pemasangan.md \
            docs/Workflow.md:docs/id/Alur-kerja.md docs/Requirements.md:docs/id/Prasyarat.md \
            docs/FAQ.md:docs/id/Tanya-jawab.md docs/Licence.md:docs/id/Lisensi.md \
            docs/nulis.md:docs/id/nulis.md docs/polish-manuscript.md:docs/id/polish-manuscript.md \
            docs/submit.md:docs/id/submit.md docs/revisi.md:docs/id/revisi.md \
            docs/slr-cowork.md:docs/id/slr-cowork.md docs/visualisasi-data.md:docs/id/visualisasi-data.md; do
  en=${pair%%:*}; id=${pair##*:}
  a=$(grep -cE '^#{2,3} ' "$en" || true); b=$(grep -cE '^#{2,3} ' "$id" || true)
  if [ "$a" != "$b" ]; then
    echo "  ✗ $en ($a bagian) tidak sejajar dengan $id ($b bagian)"
    gagal=1
  fi
done
[ "$gagal" -eq 0 ] || { echo; echo "  Sunting kedua bahasa bersamaan sebelum commit."; exit 1; }
echo "  ✓ README dan docs/ sejajar dengan padanan Indonesianya"

echo
echo "  Selesai. Commit isi dist/ agar pengguna bisa mengunduh langsung."
