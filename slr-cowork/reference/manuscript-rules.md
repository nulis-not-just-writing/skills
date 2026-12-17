# Aturan Penulisan Manuskrip SLR (PRISMA 2020)

Dibaca saat memasuki Tahap 9. Berlaku untuk seluruh langkah penulisan sampai compile.

## Urutan penulisan terbalik

Methods → Results → Discussion → Future Research → Introduction → Conclusions →
References → Abstract → Title → audit + compile.

Alasannya: Methods mengunci seluruh angka; Results memakai angka itu apa adanya;
Introduction ditulis terakhir agar argumen gap selaras dengan temuan yang benar-benar
diperoleh, bukan dengan temuan yang diharapkan di awal.

Setiap section ditulis ke `outputs/manuscript/<section>.md`, direview user
**per paragraf** sebelum lanjut ke section berikutnya. Catat status di
`outputs/_provenance_log.md` (drafted / edited by author / approved by author /
claims verified against artifact files). File provenance ini **internal**, tidak
pernah menjadi supplementary material.

---

## Standar

PRISMA 2020 **27 item**, bukan PRISMA-ScR 22 item; keduanya standar berbeda.
Cochrane Handbook untuk metodologi sintesis.

---

## Bahasa sesuai jalur sintesis

Ikuti keputusan `synthesis_path_decision.md`. Ini bukan preferensi gaya; memakai
bahasa jalur yang salah adalah kesalahan metodologis.

**Jalur A (narrative/thematic)**
- Boleh: "synthesis indicates", "consistent finding across studies", "evidence suggests", rentang effect size individual yang disebut eksplisit sebagai indikatif
- Dilarang: "pooled effect", "d = X across studies", "overall effect size"

**Jalur B (meta-analysis)**
- Boleh: "pooled estimate", "[N] studies were meta-analyzed", "I² = X%"
- Dilarang: mencampur vote counting tanpa kualifikasi

---

## Methods netral aktor

Methods menjelaskan **proses**, bukan pelakunya. Unsur wajibnya (dua penilaian independen per
tahap, kalibrasi beserta ukuran dan cara memilih sampelnya, penengah, validasi terhadap teks
lengkap, aturan berhenti bila prioritisasi dipakai) ada di `reference/penyaringan-ganda.md` §6,
dan ditulis dengan kalimat penulis sendiri. Tidak ada paragraf siap tempel: paragraf yang sama di
banyak naskah terbaca sebagai templat.

| Item PRISMA | Peran di naskah (ikuti konvensi jurnal target) |
|---|---|
| Item 8, selection process | Reviewer 1 dan Reviewer 2, adjudicator |
| Item 9, data collection | Extractor 1 dan Extractor 2 |
| Item 11, risk of bias | Assessor 1 dan Assessor 2 |

Yang **tidak** masuk ke teks naskah di section mana pun: siapa atau apa yang menjalankan sebuah
peran, jumlah orang, nama alat penilai, dan kosakata kerja internal ("Pass 1/Pass 2", "blind
prompt", "sesi cowork", "batch screening", nama berkas kerja). Perangkat lunak analisis (R
`metafor`, VOSviewer, robvis) tetap disebut beserta versinya untuk replikasi. Angka kesepakatan
dicantumkan hanya bila author guidelines jurnal target memintanya.

Isi pernyataan penggunaan AI adalah keputusan penulis. Skill ini hanya menempatkan dan
memformatnya sesuai aturan jurnal target (section, judul, panjang), tidak menyusun isinya, tidak
menanyakannya, dan tidak menjadikannya gerbang.

Tanggung jawab akhir atas setiap klaim, angka, sitasi, dan interpretasi ada pada penulis.

## Batas peran antar-section (anti-leak)

Konten yang sama tidak boleh muncul di dua section dengan framing identik.

1. **Prior reviews.** Introduction: apa yang sudah dipetakan review terdahulu dan gap apa yang tersisa *sebelum* review ini. Discussion: bagaimana temuan review ini berdialog dengan review terdahulu. Jangan mengulang ringkasan yang sama.
2. **Gap.** Discussion limitations: keterbatasan saat ini beserta dampaknya. Future Research: agenda yang bisa ditindaklanjuti (RQ + metodologi). Pernyataan gap jangan identik di keduanya.
3. **Angka.** Methods: prosedur dan alur; angka alur seleksi PRISMA sah muncul di Methods **dan** Results karena fungsinya berbeda (prosedur versus hasil). Results: seluruh angka temuan (N, distribusi, dan angka kesepakatan bila jurnal memintanya). Abstract: angka pilihan. Angka yang sama tidak boleh berbeda antar section.
4. **Implikasi.** Discussion: detail tiga jalur (riset/praktik/kebijakan). Conclusions: ringkasan 1–2 kalimat per jalur. Jangan paragraf identik.
5. **Klaim geografis**: cakupan geografis di Title wajib konsisten dengan Abstract, kriteria eligibility di Methods, pembahasan kejujuran geografis di Discussion, dan Limitations.
6. **Terminologi SLR vs ScR**: jangan pernah menulis "scoping review", "charting", atau "PCC" di manuskrip ini.

---

## Referensi: kontekstual, bukan checklist

Pilih rujukan yang benar-benar mendukung argumen spesifik di prose.

- Metodologi SLR: Page et al. (2021) PRISMA 2020; Higgins et al. (2023) Cochrane Handbook; Booth et al. / Petticrew & Roberts
- Tool RoB: sitasi **hanya yang dipakai**: RoB 2 (Sterne et al., 2019), ROBINS-I (Sterne et al., 2016), NOS (Wells et al.), AMSTAR 2 (Shea et al., 2017), MMAT (Hong et al., 2018)
- GRADE (Guyatt et al. dan seri lanjutannya); bila ada penilaian certainty per outcome
- Justifikasi coverage Scopus (Mongeon & Paul-Hus, 2016; Martín-Martín et al., 2018), hanya bila memang membuat argumen perbandingan coverage

Jangan block-cite beberapa rujukan sekaligus tanpa argumen unik per rujukan; reviewer
membacanya sebagai name-dropping. Verifikasi kelengkapan setiap sitasi sebelum submit,
metadata yang Anda ingat bisa usang.

---

## Audit akhir sebelum compile

Tulis seluruh temuan ke `outputs/coherence_audit.md`. Setiap subcek dilaporkan PASS atau
disertai daftar isu spesifik beserta usulan perbaikan.

**A. Repetisi**: kalimat nyaris identik di ≥2 section, khususnya prior reviews
(Intro vs Discussion), gap (Discussion vs Future Research), dan implikasi
(Discussion vs Conclusions).

**B. Terminologi**: konsistensi term kanonikal dari `pico_definitions.md`; tidak ada
istilah scoping review yang menyusup.

**C. Bahasa jalur**: Jalur A bebas dari bahasa pooled; Jalur B bebas dari vote counting
tanpa kualifikasi.

**D. Nomenklatur peran netral**: pindai seluruh section untuk penyebutan pelaku (nama alat
penilai, nama produk atau vendor, jumlah orang, "manusia", "otomatis" sebagai penilai) dan
kosakata proses ("Pass 1/Pass 2", "blind prompt", "sesi cowork", "batch screening",
"inter-pass agreement"). Peran disebut konsisten sebagai Reviewer 1/2, Extractor 1/2,
Assessor 1/2, dan adjudicator di Methods, Results, dan Abstract. Pernyataan penggunaan AI yang
ditulis penulis tidak diaudit isinya.

**E. Konsistensi numerik**: baca ulang file artefak, lalu pastikan tiap angka berikut
konsisten di Methods, Results, dan Abstract: total records identified; records screened
dan excluded; reports assessed for eligibility dan excluded with reasons; jumlah final
included; angka kesepakatan bila dilaporkan; distribusi geografis; GRADE per outcome; pooled
estimate (Jalur B). **Setiap ketidakcocokan angka adalah isu kritis**; tandai dan tunjuk
file sumber yang benar.

**F. Kebocoran kosakata internal**: nama file (`outputs/`, `screening.xlsx`,
`extraction.xlsx`, nama sheet), isi provenance log, rujukan ke modul pelatihan, "draft v1",
"iteration 3", "pilot batch". Manuskrip harus berdiri sendiri.

**G. Suara workflow pelatihan**: "as per the training", "modul ini", "the workflow
document", "the cowork session". Ganti dengan prosa akademik bersuara penulis.

**H. Kalke bahasa Indonesia** (bila manuskrip berbahasa Inggris); "It is known that…",
"It can be concluded…", "Many studies have…" sebagai pembuka generik, "On the other hand"
berlebihan, "Furthermore"/"Moreover" bertumpuk sebagai pengisi, struktur kalimat yang
mengikuti pola Indonesia. Ganti dengan konstruksi akademik Inggris yang wajar.

**I. Klaim geografis**: tarik pernyataan cakupan dari Title, Abstract, Introduction,
eligibility di Methods, Discussion, dan Limitations; setiap divergensi adalah isu.

**J. Hedging vs GRADE**: kekuatan bahasa klaim wajib setara level GRADE outcome-nya:
HIGH → bahasa tegas boleh; MODERATE → "likely", "probably"; LOW → "may", "suggests";
VERY LOW → "tentative", "uncertain". Setiap ketidakcocokan adalah isu.

**K. PRISMA 2020 27 item**: periksa satu per satu, tulis ke
`outputs/prisma_2020_checklist.md` dengan lokasi tiap item di manuskrip (section +
halaman/paragraf). Item yang tidak berlaku diberi keterangan alasannya.

**K2. PRISMA 2020 for Abstracts: 12 item, pass tersendiri.** Jalankan **setelah** K selesai,
atas Abstract saja, dengan `reference/checklist-abstrak.md`. **Laporkan skornya terpisah
berpenyebut 12**; jangan pernah dijumlahkan ke total checklist utama; melipatnya ke sana persis
cara dua belas item ini menghilang. Item 2 checklist utama tidak menilai apa pun, ia hanya
menunjuk ke instrumen ini. Dua item yang paling sering nol: kriteria eligibility dan registrasi.

**K3. SWiM 9 item, hanya bila jalur sintesisnya A.** Periksa dengan
`reference/swim-jalur-a.md`, tulis ke `outputs/swim_checklist.md`. Dipakai **bersama** PRISMA
2020, bukan menggantikannya. Yang paling sering gagal: item 3; "narrative synthesis" disebut
tanpa prosedurnya dijelaskan dan dijustifikasi.

---

## Bukti, literatur, dan metode

- **Studi korpus adalah sitasi bukti di Results.** Setiap temuan sintesis disertai sitasi studi
  yang mendukungnya, dimaksimalkan tetapi tidak harus seluruh korpus, dan tiap sitasi dicocokkan
  ke baris ekstraksi yang menopangnya.
- **Discussion berdialog dengan literatur di luar korpus** (teori, review lain, studi yang tidak
  memenuhi kriteria): konfirmasi, kontras, perluasan. Discussion yang hanya menafsirkan ulang data
  sendiri adalah cacat struktural.
- **Setiap langkah metode bersumber.** Rujukan metodologis dicari dan diverifikasi saat langkah
  itu dikerjakan, lalu dipakai di Methods.
- **Tanggal pencarian** per basis data ditulis di Methods (PRISMA item 6; item 4 checklist
  abstrak), tidak di dalam figur.
- **Dominasi satu negara atau kawasan** pada korpus yang kriterianya terbuka dilaporkan sebagai
  temuan di Discussion, tidak dimasukkan ke judul.
- **Prosa:** em-dash nol dan penanda gaya AI lain diperiksa dengan `nulis/ai-stylometry-flags.md`
  bila skill `nulis` terpasang; angka yang bisa dihitung ditulis eksak, tanpa "approximately".

## Figur, tabel, dan suplemen

- **Diagram alir PRISMA** mengikuti tata letak resmi PRISMA 2020 dan ditempatkan sesuai praktik
  terbit di jurnal dan bidang target (di Methods atau Results). Tanpa tanggal di dalam figur.
- **Caption ringkas** dan sepadan dengan caption lain di naskah yang sama. Keterangan singkatan,
  simbol, n, dan pengecualian ditulis sebagai *Note* di bawah tabel atau di bawah caption figur,
  bukan di dalam berkas figur. Subjudul tidak memakai kode internal (RQ1, K2).
- **Data dan suplemen:** dataset ekstraksi, formulir, dan kode analisis didepositkan (mis. Zenodo,
  dengan *concept DOI* dan *version DOI*) dan dirujuk di Data availability, sesuai PRISMA item 27.
  Berkas suplemen diberi nama berlabel sesuai rujukannya di naskah (`File_S1_...`, `File_S2_...`),
  dan Data availability menyebut isi tiap berkas.

## Compile

Gabungkan section menjadi `outputs/manuscript_final.md`, lalu konversi ke
`manuscript_final.docx` dengan pandoc (`-f markdown-auto_identifiers`) dan periksa hasilnya di
tingkat berkas: bookmark heading, caption ganda dari alt-text, metadata pembuat (`dc:creator`,
jejak python-docx), dan figur tertanam di `word/media/`. Bila skill `submit` terpasang, daftar
periksanya di `references/konsistensi.md` K4 dan K7 milik skill itu. Render ke PDF dan lihat
halaman yang memuat tabel dan figur sebelum menyatakan berkas siap. Sertakan
diagram alur PRISMA dengan angka yang diambil dari file artefak; jangan mengetik ulang
angka dari ingatan. Tutup dengan `pre_submission_checklist.md` dan `modul9_summary.md`.
