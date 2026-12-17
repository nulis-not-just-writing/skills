# Flag AI Generative Stylometry

Tujuan: menghilangkan penanda gaya tulisan AI generatif dari naskah. Ini tidak dimaksudkan untuk mengelabui detektor; penanda ini membuat prosa terbaca generik dan hampa, dan **menurunkan kredibilitas di mata reviewer** jurnal Q1. Editor makin terlatih mengenalinya, dan naskah yang "berbau AI" sering di-desk-reject atau dicurigai integritasnya. Suara ilmiah yang autentik lahir dari kalibrasi klaim dan kepadatan substansi, dua hal yang justru dinilai tinggi.

**Berkas ini adalah daftar kanonik penanda AI untuk ketiga skill menulis.** `polish-manuscript` (dimensi 6) merujuk ke sini alih-alih menyimpan daftarnya sendiri; `submit` memakainya lewat rujukan yang sama. Bila menambah penanda baru, tambahkan di sini, jangan di tempat lain.

Jalankan audit ini sebagai bagian dari mode audit dan sebelum submit (gerbang pra-submisi ada di skill `submit`).

## 0. Cara memeriksa

1. **Baca berkas ini utuh lebih dulu**, lalu baca naskah **kalimat demi kalimat** terhadap daftar di bawah. Penanda struktural (§4) hanya terlihat saat dibaca: regex tidak tahu bahwa lima kalimat beruntun memakai pola antitesis yang sama.
2. Hitungan skrip (em-dash, titik dua, kata penanda, burstiness) **hanya menunjukkan tempat yang perlu dilihat**. Setiap temuan skrip diperiksa dengan membaca sebelum dilaporkan, dan positif palsu dinyatakan sebagai positif palsu (mis. titik koma pemisah sitasi APA di dalam kurung, bentuk posesif *Hake's (1998)* yang terbaca sebagai sitasi tanpa entri).
3. Kelulusan skrip **tidak pernah** dilaporkan sebagai bukti naskah bersih.

## 1. Bagaimana stylometry/detektor menandai teks
Dua sinyal utama yang dipakai model deteksi (mis. berbasis perplexity dan burstiness):
- **Perplexity rendah**: pilihan kata terlalu dapat diprediksi, klise, "aman".
- **Burstiness rendah**: panjang dan ritme kalimat terlalu seragam; manusia bervariasi (kalimat pendek tajam diselingi kalimat panjang kompleks).

Implikasi menulis: **variasikan panjang dan struktur kalimat**, pakai istilah teknis presisi khas bidang (bukan kata umum megah), dan biarkan ritme naik-turun. (Ingat temuan empiris: abstrak paper highly-cited justru lebih kompleks dan bervariasi secara sintaksis; lihat `sections/title-abstract.md`.)

## 2. Kosakata penanda (lexical tells), ganti dengan istilah bidang
Kata/frasa yang overrepresented di teks LLM dan jarang di prosa ilmiah asli:
- Verba tren: *delve into, underscore, showcase, leverage, navigate, foster, unlock, harness, illuminate, spotlight*
- Adjektiva kosong-megah: *pivotal, crucial, vital, robust, comprehensive, nuanced, multifaceted, intricate, seamless, meaningful, significant* (bila non-statistik), *rich, holistic, transformative*
- Metafora klise: *tapestry, landscape, realm, arena, at the forefront, in the ever-evolving world of, a testament to*
- Nomina hampa: *insights, dynamics, complexities, interplay, synergy, framework* (bila tak dirujuk konkret)

Aturan: bila kata bisa dipakai di paper bidang apa pun tanpa berubah makna, kemungkinan itu penanda. Ganti dengan istilah yang hanya bermakna di bidang Anda.

## 3. Frasa boilerplate dan meta-komentar, hapus
- "It is important to note that...", "It is worth mentioning that...", "It should be emphasized that..." → langsung nyatakan isinya.
- "In today's world / In the modern era / In recent years" sebagai pembuka basa-basi.
- "This section will discuss...", "As mentioned earlier..." berlebihan (over-signposting). Rujukan mundur secukupnya wajar; rujukan **maju** ("see Section 5") berarti section itu tidak berdiri sendiri. Lihat `coherence.md` §3, dan `cek-redundansi-section.py` di skill `polish-manuscript` bila terpasang.
- Kalimat ringkasan hampa: "In conclusion, this study has shown the importance of...", "Overall, these findings highlight..." tanpa isi baru.
- "plays a crucial role in", "sheds light on", "paves the way for".

## 4. Pola struktural yang menciri
- **Keseragaman ritme**: banyak kalimat 20–25 kata beruntun. Pecah; selingi kalimat pendek.
- **Deret kalimat pendek dramatis**: tiga atau lebih kalimat pendek berpanjang seragam berturut-turut ("The gap is real. The cost is high. The fix is simple."). Variasi yang dibuat-buat ini sama mekanisnya dengan ritme rata.
- **Triadic overload (tricolon)**: obsesi daftar tiga item ("X, Y, and Z") berulang di banyak kalimat.
- **"Not only... but also"** dan **"From X to Y"** yang berulang.
- **Antitesis berpola**: "It's not just X, it's Y", "This isn't merely … it's …"; di naskah Indonesia "bukan X, melainkan Y" dan "bukan sekadar X, tetapi Y". Sekali mungkin efektif; berulang jadi tanda tangan mesin.
- **Paragraf simetris**: semua paragraf sekitar empat kalimat dengan pola topik→elaborasi→contoh→transisi yang identik.
- **Paragraf satu kalimat**: paragraf argumen yang hanya berisi satu kalimat. Gabungkan dengan paragraf yang ia dukung, atau kembangkan.
- **"This" menggantung**: "This shows...", "This suggests..." tanpa nomina ("This *finding* suggests..."). Selalu beri nomina ringkasan.
- **Over-hedging seragam**: semua klaim dikaburkan tanpa kalibrasi. Hedge harus proporsional dengan bukti (lihat kalibrasi per bidang di `sections/discussion.md`).
- **Parallelism berlebih**: setiap kalimat berstruktur cermin, terasa mekanis.
- **Enumerasi kaku**: "First,/Firstly, … Second,/Secondly, … Third," di awal kalimat berurutan. Ganti dengan transisi yang mengalir atau integrasikan penomorannya ke dalam argumen.
- **Heading bertitik dua berulang**: subjudul berpola "Konsep: Penjelasan" di banyak section. Judul artikel mengikuti konvensi jurnal target; yang menjadi penanda adalah pola yang diulang di heading.

## 4a. Tanda baca penciri (punctuation tells), paling sering ditandai reviewer
- **Em-dash (—): nol di prosa naskah.** LLM gemar menyisipkan em-dash untuk aposisi atau penekanan ("the method — which we developed — shows..."). Ganti dengan koma, tanda kurung, titik dua untuk daftar sejati, atau pecah jadi dua kalimat. Dua pengecualian saja: em-dash di dalam **judul karya yang disitasi verbatim** (mengubahnya memalsukan sitasi), dan tanda yang diwajibkan gaya rumah jurnal target secara tertulis. En-dash untuk rentang angka (`0–100`, `2020–2026`) bukan sasaran. Aturan yang sama berlaku untuk teks yang **tergambar di figur** (judul panel, label sumbu, anotasi).
- **Titik dua (:) berlebihan.** Pola khas AI: kalimat pengantar diikuti ":" lalu daftar/penjelasan, berulang-ulang ("The results reveal three insights:", "This raises a question:"). Pakai titik dua hanya bila benar-benar memperkenalkan daftar atau kutipan formal; selebihnya tulis sebagai kalimat utuh.
- **En-dash dan bullet** di tempat yang seharusnya prosa mengalir; hindari mengubah paragraf argumen jadi daftar berpoin.
- **Semicolon (;) bertebaran** sebagai perekat serba-guna. Pakai hemat dan hanya untuk memisah klausa independen terkait.
- Aturan praktis untuk titik dua: baca satu halaman dan hitung. Bila lebih dari satu-dua per halaman tanpa alasan kuat (daftar/kutipan sejati), pangkas. Untuk em-dash tidak ada kuota: setiap kemunculan di luar dua pengecualian di atas diganti.

## 4b. Tipografi, jejak tempel dari editor AI
Penanda yang tertinggal ada pada karakternya, bukan pada kata. Paling sering muncul pada naskah yang disalin-tempel dari jendela chat.
- **Unicode "cerdas"**: curly quotes (" " ' '), karakter elipsis tunggal (…) alih-alih tiga titik, en-dash di tempat hyphen, dan non-breaking space yang tak disengaja. Normalkan sesuai gaya jurnal/kelas dokumen; di LaTeX ini juga sumber galat kompilasi.
- **Penekanan berlebihan**: **bold** pada kata kunci di tengah kalimat, dan paragraf argumen yang dipecah jadi bullet/numbered list. Naskah jurnal menuntut prosa mengalir; daftar berpoin dipakai hemat dan hanya bila isinya memang enumeratif.
- **Emoji dan simbol dekoratif**: nol toleransi di naskah ilmiah.
- **Heading bertingkat berlebihan**: pembagian sub-sub-section setiap dua paragraf, khas keluaran AI yang menstrukturkan segalanya.

## 4c. Naskah berbahasa Indonesia
Penanda di atas berlaku juga untuk naskah Indonesia. Beberapa penanda khas bahasa Indonesia:
- **Kalimat diawali kata depan atau konjungsi**: *di, dengan, ke, dari, pada, untuk, dan, namun, sehingga*. Kalimat "Dengan demikian, …" atau "Namun, …" di awal kalimat adalah kebiasaan terjemahan mesin; susun ulang agar subjek atau gagasan berada di depan ("Hasil ini menunjukkan …"). Periksa pada setiap revisi, karena teks baru paling sering membawanya.
- **Paragraf dibuka kalimat penanda yang menggantung**: kalimat pendek yang hanya mengumumkan topik ("Hal ini penting." "Ada dua temuan utama.") lalu baru diisi di kalimat berikutnya. Buka paragraf dengan klaimnya sendiri.
- **Diksi serapan yang terdengar diterjemahkan**: *krusial* (pakai *penting*), *rerata* (pakai *rata-rata*), *kohort* untuk angkatan siswa/mahasiswa (pakai *angkatan*; dalam epidemiologi *kohort* adalah istilah teknis dan tetap), *signifikan* untuk makna non-statistik (pakai *besar*, *berarti*, *nyata*).
- **Sitasi sebagai subjek pengutip**: "Modul X menyebut bahwa …", "Meta-analisis Y (2014) memperkuat …". Gaya artikel jurnal bereputasi menjadikan gagasan sebagai subjek dan sumber di dalam kurung ("Umpan balik formatif menaikkan capaian belajar (Y, 2014)").

## 5. Risiko integritas khas akademik (paling berbahaya)
- **Sitasi halusinasi**: LLM mengarang referensi yang tampak nyata (nama, tahun, jurnal, bahkan DOI palsu). **WAJIB verifikasi setiap sitasi** sebelum masuk naskah, dengan cara apa pun yang tersedia (tangga di bawah). Ini penyebab retraction dan tuduhan misconduct.
- **Klaim tanpa sumber** yang disajikan seolah fakta mapan ("Studies have shown that..." tanpa studi nyata).
- **Angka/statistik yang tidak berasal dari data Anda**: cek silang setiap angka dengan Results. Angka yang bisa dihitung ditulis eksak; "approximately" hanya untuk besaran yang memang taksiran.
- **Parafrase generik literatur** yang tak mencerminkan isi sebenarnya paper yang disitir.
- **Konten metodologis samar** yang tidak sesuai apa yang benar-benar dilakukan, bahaya khusus di Methods.

### Pola sitasi karangan yang sering lolos
Sitasi hasil karangan jarang sepenuhnya palsu. Ia biasanya setengah benar, sehingga pemeriksaan sekilas meloloskannya:

| Pola | Contoh bentuknya | Cara menangkap |
|---|---|---|
| Penulis pertama salah, DOI benar | DOI resolve ke paper yang topiknya cocok, tetapi penulis pertamanya orang lain | cocokkan **penulis pertama** di halaman DOI, jangan berhenti pada "DOI resolve" |
| DOI menunjuk paper lain | DOI sah tetapi milik artikel yang sama sekali tak berhubungan | cocokkan **judul** di halaman DOI |
| Tahun meleset | tahun online-first tertukar dengan tahun terbitan cetak, atau selisih satu dekade | pakai tahun terbitan versi rekaman (volume/terbitan) dan konsisten di seluruh naskah |
| Jumlah penulis salah | "Deng et al." padahal penulisnya hanya Deng & Karia | baca daftar penulis lengkap |
| Jurnal salah | tahun dan judul benar, nama jurnal milik penerbit lain | cocokkan nama jurnal di Crossref |
| "Sitasi" berupa deskripsi | `[Judul kira-kira, Jurnal, Tahun]` di dalam kurung siku | cari karyanya; bila tak ditemukan, tandai belum terverifikasi |
| Preprint untuk klaim kunci | sumber hanya SSRN/arXiv padahal versi terbitnya ada atau ada sumber peer-review lain | ganti dengan versi terbit bila ada |

Perbaikan entri bibliografi **selalu ikut mengubah sitasi di dalam teks**. Daftar pustaka diperiksa dua arah: setiap sitasi di badan teks punya entri, dan setiap entri disitasi di badan teks.

ORCID penulis (termasuk yang diberikan user) diperiksa checksum ISO 7064 MOD 11-2 dan dicocokkan ke registri `orcid.org` sebelum dipakai.

### Tangga verifikasi sitasi (kanonik untuk nulis, polish-manuscript, submit)
Pakai tingkat tertinggi yang tersedia di lingkungan user, dan jangan berasumsi MCP terpasang:

1. **MCP `scholar` / `zotero`** bila ada. Paling akurat: metadata penuh, bisa membaca isi paper, dan mendeteksi retraction.
2. **`WebSearch` + `WebFetch`** bila MCP tak ada. Resolusikan DOI lewat `doi.org`, lalu cocokkan **judul, penulis pertama, tahun, dan nama jurnal** di halaman penerbit atau Crossref. DOI yang tidak resolve adalah tanda kuat sitasi karangan.
3. **Keduanya tak tersedia** → tandai eksplisit **"BELUM TERVERIFIKASI"** dan minta user memeriksa sendiri.

Aturan yang tidak boleh dilanggar di ketiga tingkat: **sitasi tidak pernah dianggap benar karena "terlihat masuk akal"**. Kombinasi penulis-tahun-jurnal yang tampak wajar justru pola khas sitasi halusinasi. Metadata tidak pernah dilengkapi dari ingatan. Laporkan status verifikasi apa adanya; naskah dengan sepuluh sitasi terverifikasi lebih baik daripada tiga puluh yang diasumsikan benar.

## 6. Checklist audit (jalankan sebelum submit)
- [ ] Tidak ada verba/adjektiva tren dari daftar §2 yang tak berfungsi
- [ ] Tidak ada frasa boilerplate/meta-komentar hampa (§3), tidak ada rujukan maju antar-section
- [ ] Panjang dan struktur kalimat bervariasi (burstiness), tanpa deret kalimat pendek dramatis
- [ ] Antitesis berpola dan tricolon tidak berulang; tidak ada paragraf argumen satu kalimat
- [ ] **Em-dash nol** di prosa dan di teks figur (kecuali judul karya yang disitasi verbatim)
- [ ] Titik dua hemat: hanya untuk daftar/kutipan sejati
- [ ] Tiap "This/These" punya nomina ringkasan
- [ ] Hedging proporsional dengan bukti, bukan kabut seragam
- [ ] Naskah Indonesia: tidak ada kalimat diawali kata depan/konjungsi, tidak ada paragraf yang dibuka kalimat penanda menggantung (§4c)
- [ ] **Setiap sitasi terverifikasi nyata** (judul, penulis pertama, tahun, jurnal, DOI), daftar pustaka cocok dua arah, nol toleransi
- [ ] Setiap angka cocok dengan data/Results, dan angka yang bisa dihitung ditulis eksak
- [ ] Istilah teknis presisi bidang menggantikan kata umum megah
- [ ] Prosa terdengar seperti penulis manusia yang menguasai bidangnya, bukan ringkasan ensiklopedia

## Catatan sikap
Tujuan menghapus penanda ini adalah menulis dengan suara ilmiah sendiri: spesifik, terkalibrasi, padat substansi, jujur pada sumber. Lolos detektor hanyalah efek sampingnya. Kebijakan disclosure penggunaan AI di jurnal target tetap dipatuhi; isinya urusan penulis, dan skill ini tidak menanyakan atau menilai peran AI dalam riset user.
