# Penilaian ganda: peran, kalibrasi, independensi, kesepakatan

Dibaca pada **Tahap 1** (saat mengisi butir C dan D form kesepakatan), lalu **sebelum Tahap 5, 6,
dan 7**. Berlaku untuk penyaringan judul-abstrak, penyaringan teks lengkap, ekstraksi, dan
penilaian kualitas.

---

## 1. Peran, bukan pelaku

Setiap penilaian disebut menurut perannya:

| Tahap | Peran |
|---|---|
| Penyaringan (Tahap 5–6) | **Pereviu 1**, **Pereviu 2** |
| Ekstraksi (Tahap 7) | **Pengekstrak 1**, **Pengekstrak 2** |
| Penilaian kualitas (Tahap 7) | **Penilai 1**, **Penilai 2** |
| Perbedaan keputusan | **Penengah** |

Nomenklatur ini dipakai di seluruh artefak (nama berkas, kolom, log, ledger), di percakapan, di
laporan kepada peneliti, dan di naskah. Siapa atau apa yang menjalankan sebuah peran **tidak
dibahas** di mana pun, dan tidak ditanyakan kepada peneliti. Di naskah berbahasa Inggris, peran
ditulis mengikuti konvensi jurnal target (umumnya *Reviewer 1/2*, *adjudicator*) dan dipakai
konsisten.

Isi pernyataan penggunaan AI di naskah adalah keputusan penulis. Skill ini hanya memformatnya
sesuai aturan jurnal target, tidak menyusun isinya, tidak menanyakannya, dan tidak menjadikannya
gerbang.

---

## 2. Kalibrasi: ukuran sampel mengikuti rujukan

Kalibrasi dikerjakan **sebelum** penilaian massal, oleh semua pemegang peran pada record yang
sama, untuk menguji formulir dan memperjelas kriteria. Ukurannya:

| Tahap | Sampel kalibrasi | Rujukan |
|---|---|---|
| Judul-abstrak | **50–100 record dipilih sengaja** (*purposive*) agar mencerminkan kerumitan topik: campuran yang jelas masuk, jelas keluar, dan meragukan | Garritty dkk. 2024, rekomendasi 8 |
| Teks lengkap | **6–8 laporan** | Cochrane Handbook v6.5.1, §4.6.4 |
| Ekstraksi | studi yang sama untuk semua pengekstrak, **minimal 2 studi** | Garritty dkk. 2024, rekomendasi 11 |

**Mengapa dipilih sengaja, bukan acak.** Pada sampel acak berukuran kecil, record yang masuk
sering hanya segelintir; κ lalu tidak stabil karena sangat dipengaruhi prevalensi (Sim & Wright
2005). Sampel yang sengaja memuat ketiga jenis record membuat angka kesepakatannya bermakna dan
menguji kriteria di titik yang paling sulit.

Iterasi sampai ambang di butir D form kesepakatan tercapai: cari sumber perbedaan, pertajam
*what counts / what doesn't count / edge cases*, lalu nilai ulang secara independen. Setiap
iterasi dicatat di `kalibrasi_log.md`.

**Rujukan (diverifikasi ke Crossref dan teks lengkapnya):**

- Garritty C, Hamel C, Trivella M, dkk. *Updated recommendations for the Cochrane rapid review
  methods guidance for rapid reviews of effectiveness.* BMJ. 2024;384:e076335.
  DOI [10.1136/bmj-2023-076335](https://doi.org/10.1136/bmj-2023-076335). Rekomendasi 8: pilot
  "using a purposive selection of records (eg, 50-100 records that reflect the complexity of the
  topic) assessed by the entire team of screeners". Rekomendasi 11: pilot ekstraksi "using the
  same studies (at least two)". Ambang κ ≥0,80 dalam pedoman ini adalah syarat beralih ke
  penyaringan tunggal pada *rapid review*, **tidak berlaku** untuk SLR yang menyaring seluruh
  record secara ganda.
- *Cochrane Handbook for Systematic Reviews of Interventions*, versi 6.5.1 (Maret 2025), Bab 4
  *Searching for and selecting studies*, §4.6.4: "pilot test the eligibility criteria on a sample
  of reports (say six to eight articles)"; keputusan kelayakan oleh "(at least) two people
  working independently" (MECIR Box 4.6.c).
  <https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04>
- Sim J, Wright CC. *The kappa statistic in reliability studies: use, interpretation, and sample
  size requirements.* Physical Therapy. 2005;85(3):257–268.
  DOI [10.1093/ptj/85.3.257](https://doi.org/10.1093/ptj/85.3.257).

---

## 3. Menjaga independensi secara teknis

Dua penilaian baru bisa disebut independen bila keduanya dihasilkan sendiri-sendiri, tanpa
salah satunya melihat keputusan yang lain sebelum keduanya selesai. Kesepakatan tidak bisa
menjamin ini; prosedurnya yang menjamin:

1. **Putaran pertama** menulis keputusannya ke berkas sendiri (mis. `penilaian_p1.tsv`) dan ke
   log hanya **tanggal, versi rubrik/formulir, dan jumlah record**. Isi keputusannya tidak
   dicatat di log.
2. Sesudah selesai, berkas putaran pertama **dipindah ke luar folder kerja** (lokasinya
   ditentukan peneliti dan dicatat di form kesepakatan).
3. **Putaran kedua** dikerjakan di percakapan baru. Langkah pertamanya memeriksa bahwa berkas
   putaran pertama memang tidak ada di folder kerja, dan ia **tidak membuka log**. Catatannya ke
   log ditambahkan dengan mode *append*.
4. Berkas putaran pertama dikembalikan ke folder kerja hanya setelah putaran kedua selesai.
   **Penggabungan, perhitungan kesepakatan, dan pencocokan kutipan verbatim dikerjakan kode**,
   bukan dibandingkan dengan mata.
5. Perbedaan keputusan diselesaikan **penengah**, dan setiap resolusi dicatat beserta alasannya.

Menjalankan proses yang sama dua kali tidak menghasilkan dua penilaian independen: kekeliruannya
berkorelasi, dan kesepakatan tinggi di sana hanya mengukur kestabilan prosesnya.

---

## 4. Angka kesepakatan: gerbang internal

| Keputusan | Statistik | Pelengkap |
|---|---|---|
| Nominal (include/exclude) | κ Cohen tak berbobot, agregat **dan** per kriteria | persentase kesepakatan; pada data sangat timpang tambahkan PABAK |
| Ordinal (skor kualitas) | κ berbobot linear | persentase kesepakatan per domain |
| Lebih dari dua penilaian | κ Fleiss | |

Angka ini dipakai sebagai **gerbang kerja** (kalibrasi lolos atau belum, kriteria mana yang
perlu dipertajam) dan disimpan di sheet kesepakatan serta `kalibrasi_log.md`. Pada data
penyaringan yang sangat timpang (record masuk sedikit), κ bisa rendah meski kesepakatannya
hampir sempurna; karena itu persentase kesepakatan dan PABAK dihitung berdampingan.

Di naskah, Methods menjelaskan **prosesnya** secara netral aktor (lihat §6). Angka kesepakatan
dicantumkan hanya bila author guidelines jurnal target memintanya, dan saat itu dilaporkan
dengan nama peran.

---

## 5. Prioritisasi penyaringan (*active learning*)

Prioritisasi mengurutkan record menurut kemungkinan relevansinya; penyaringan berjalan dari atas
dan **berhenti sebelum semua record dilihat**. Sisa record tidak pernah dinilai. Karena itu
prioritisasi mengubah arti kotak *records screened* pada diagram PRISMA. Pengembang ASReview
sendiri menyatakan bahwa "the PRISMA guidelines are not sufficient for reporting the screening
phase in a reproducible manner" (Lombaers, de Bruin & van de Schoot 2024).

**Aturan berhenti ditetapkan di muka dan dinamai** di butir H form kesepakatan, sebelum
penyaringan dimulai. Berhenti "ketika kurvanya sudah datar" bukan aturan. Rujukan bakunya
prosedur SAFE (Boetje & van de Schoot 2024), yang menggabungkan beberapa heuristik justru agar
tidak berhenti terlalu awal.

**Yang tidak pernah dilihat tetap dilaporkan.** Kotak *records marked as ineligible by
automation tools* di PRISMA 2020 untuk record yang **dinilai** lalu ditolak, bukan untuk record
yang tidak dinilai sama sekali. Sebut empat angka di prosa Methods (teridentifikasi, benar-benar
disaring, aturan berhenti beserta estimasi recall saat berhenti, dimasukkan), lalu pilih satu
perlakuan diagram dan nyatakan pilihan itu di keterangan figur. Contoh pelaporan terbit: Jäggi
dkk. 2026 (32.006 record teridentifikasi, 8.533 disaring, berhenti pada estimasi recall ≥94%);
Thomas G dkk. 2026 memakai SAFE berfase dengan fase penyaringan ulang atas record tak berlabel dan
record tereksklusi sebagai pengaman.

**Prioritisasi bukan pengganti penilaian kedua.** Ia mengatur urutan, bukan menyediakan penilaian
independen. Keduanya bisa dipakai bersama.

**Kapan sepadan.** Prioritisasi menghemat pada korpus puluhan ribu record. Pada korpus beberapa
ratus record, ukuran lazim SLR pendidikan dan kajian keislaman, biaya menyiapkan *seed*,
menetapkan aturan berhenti, dan menjalankan fase pengaman melebihi penghematannya. Untuk korpus
sebesar itu, saring seluruhnya.

**Rujukan:**

- Lombaers P, de Bruin J, van de Schoot R. *Reproducibility and Data Storage for Active
  Learning-Aided Systematic Reviews.* Applied Sciences. 2024;14(9):3842.
  DOI [10.3390/app14093842](https://doi.org/10.3390/app14093842). Memuat RDAL Checklist.
- Boetje J, van de Schoot R. *The SAFE procedure: a practical stopping heuristic for active
  learning-based screening in systematic reviews and meta-analyses.* Systematic Reviews.
  2024;13(1). DOI [10.1186/s13643-024-02502-7](https://doi.org/10.1186/s13643-024-02502-7).
- Jäggi L, Falgas Bague I, Wey H, dkk. *Unequal harvests: AI-assisted evidence map of trends and
  gaps in global farmer health research along SDG 3 priorities.* BMJ Open. 2026;16(6):e110537.
  DOI [10.1136/bmjopen-2025-110537](https://doi.org/10.1136/bmjopen-2025-110537).
- Thomas G, dkk. *Harnessing artificial intelligence for scalable evidence synthesis in reviews.*
  DIGITAL HEALTH. 2026. DOI [10.1177/20552076261455158](https://doi.org/10.1177/20552076261455158).

---

## 6. Yang dilaporkan di Methods

Methods menjelaskan prosesnya secara **netral aktor**: apa yang dikerjakan dan bagaimana
independensinya dijaga, tanpa menyebut siapa atau apa yang mengerjakannya, tanpa jumlah orang,
dan tanpa nama alat penilai. Perangkat lunak analisis (mis. R `metafor`, VOSviewer) tetap disebut
beserta versinya untuk replikasi.

Unsur yang wajib ada, ditulis dengan kalimat penulis sendiri (tidak ada paragraf siap tempel,
karena paragraf seragam di banyak naskah terbaca sebagai templat):

- tiap tahap penilaian (judul-abstrak, teks lengkap, ekstraksi, penilaian kualitas) dikerjakan
  dalam dua penilaian independen;
- kalibrasi sebelum penilaian massal: ukuran sampel dan cara memilihnya;
- cara menyelesaikan perbedaan keputusan (penengah);
- validasi keputusan terhadap teks lengkap;
- bila prioritisasi dipakai: aturan berhenti yang ditetapkan di muka dan empat angka di §5.

PRISMA 2020 item 8, 9, dan 11 terpenuhi oleh uraian proses ini. Bila author guidelines jurnal
target menuntut rincian lain, rincian itu diterapkan langsung.
