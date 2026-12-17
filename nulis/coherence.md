# Koherensi Antar Section: Benang Merah

Kualitas Q1 paling sering gagal di level **antar** section, bukan dalam section. Tujuh audit berikut dijalankan pada mode outline dan mode audit.

## 1. Rantai gap → klaim → bukti (audit inti)
Setiap RQ harus terlacak di **lima titik**. Buat tabel pelacakan:

| RQ | Gap (Intro M2) | Tujuan (Intro M3) | Desain (Methods) | Temuan (Results) | Jawaban+posisi (Discussion) | Kontribusi (Conclusion) |
|----|----|----|----|----|----|----|

Sel kosong = temuan audit. Kasus khas: RQ diumumkan tapi tak pernah dijawab; temuan dilaporkan tanpa RQ yang memayunginya ("orphan finding"); kontribusi di Conclusion tak pernah dibuktikan.

## 2. Alignment gap ↔ kontribusi
Gap yang dibangun di Move 2 harus **persis** yang diklaim terisi di Discussion/Conclusion. Bila draft-nya bergeser (sering terjadi setelah hasil keluar), perbaiki **Introduction**-nya, bukan memelintir kesimpulan. Pakai teknik **introduction ditulis dua kali**: Draft-0 Introduction sebelum Results final, tulis ulang setelahnya agar klaim se-level bukti.

## 3. Signposting
- Roadmap di akhir Introduction (Move 3 Step 3), wajib di CS dan matematika.
- Kalimat transisi pembuka section yang merujuk section sebelumnya.
- **Arah rujukan menentukan sah tidaknya.** Rujukan mundur ("as reported above") adalah navigasi wajar. Rujukan **maju** (Methods menunjuk Results untuk membenarkan pilihan analisisnya, Introduction menunjuk Discussion) berarti section itu tidak berdiri sendiri: tulis ulang agar section memikul argumennya sendiri. Rujukan silang juga tidak dipakai untuk memindahkan beban argumen ("for the rationale, see Section 4").
- Matematika (Krantz): pembaca harus selalu tahu **status setiap pernyataan**: proved / unproved / to-be-proved / will-not-be-proved.

## 4. Konsistensi istilah (terminology drift)
Satu konsep satu istilah kanonik dari Title sampai Conclusion. Buat daftar istilah kunci naskah, lalu grep sinonim liar (mis. "participants" vs "respondents" vs "subjects" untuk kelompok yang sama).

## 5. Claim–evidence mapping
Setiap klaim di Abstract, Introduction (pratinjau temuan), dan Conclusion harus punya bukti eksplisit di Results. Abstrak sering ditulis terburu-buru dan menjadi lokasi overclaiming pertama yang dilihat reviewer.

## 6. Kalibrasi lintas section
Tingkat keberanian klaim harus monoton konsisten: tidak boleh hedged di Discussion tapi bold di Abstract/Conclusion.

## 7. Satu fakta satu rumah (pembagian peran)
Setiap fakta dan argumen punya satu tempat utama:
- **Tabel membawa angka, prosa membawa argumen.** Prosa menyoroti angka kunci dari tabel, tidak menyalin seluruh isinya.
- **Methods membenarkan keputusan, Results menyajikan bukti, Discussion menafsirkannya.** Bila dua section memikul argumen yang sama secara penuh, salah satunya melepas.
- **Abstrak adalah sintesis segar**, ditulis ulang dari temuan, bukan kalimat badan naskah yang disalin. Angka di abstrak tetap identik dengan angka di Results.
- **Pengecualian yang sah:** angka alur seleksi (PRISMA) muncul di Methods dan Results karena fungsinya berbeda (prosedur versus hasil penyaringan).
- **Caption ringkas dan sepadan** dengan caption lain di naskah yang sama; keterangan (singkatan, n, simbol) ditulis sebagai *Note* di bawah tabel atau di bawah caption figur, bukan di dalam judulnya.
- **Klaim ketiadaan** ("no study has examined …") selalu bertanggal dengan batas penelusurannya.

## Benang merah khusus mixed methods (APA Publication Manual ed. 7)
Dua kewajiban naratif tambahan yang tembus section:
1. **Sequence**: urutan/hubungan studi kuanti & kuali dinarasikan (di Intro & Methods, mis. explanatory sequential).
2. **Integrasi di sepanjang paper**, tidak hanya di satu sub-bab: rasional integrasi (Intro), titik integrasi (Methods), joint display (Results), meta-inference (Discussion). Ini titik pelaporan terlemah selama ~20 tahun, jadi periksa paling ketat.

## Urutan menulis yang disarankan
Methods → Results → Draft-0 Introduction → Discussion → Final Introduction → Conclusion → Abstract → Title.
Setelah draft penuh: satu pass audit koherensi (tujuh poin di atas), lalu pass kompresi (target pangkas 20–40%, karena naskah Q1 padat).
