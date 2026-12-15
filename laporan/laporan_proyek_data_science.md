**PREDIKSI DINI NILAI AKHIR MATEMATIKA SISWA SEKOLAH MENENGAH MELALUI PEMODELAN REGRESI BERBASIS FAKTOR DEMOGRAFIS, SOSIAL, DAN SEKOLAH**

![Gambar](gambar/image11.png)

**Disusun oleh:**

1. Tazkya Syakieb Dwiningtyas (123240029)
2. Aisyah Yasmine Kirana (123240064)
3. Chatarina Giftadiyana (123240183)
4. Amalya Kumalasari (123240198)

**Dosen Pengampu:**

Dhimas Arief Dharmawan

**PROGRAM STUDI INFORMATIKA**

**JURUSAN INFORMATIKA**

**FAKULTAS TEKNIK INDUSTRI**

**UNIVERSITAS PEMBANGUNAN NASIONAL “VETERAN”**

**YOGYAKARTA**

**2026**

## Daftar Isi

- **[BAB I: *BUSINESS UNDERSTANDING*](#bab-i-business-understanding)**
  - [1.1 Latar Belakang dan Pernyataan Masalah](#11-latar-belakang-dan-pernyataan-masalah)
  - [1.2 *Stakeholder*](#12-stakeholder)
  - [1.3 Tujuan (SMART)](#13-tujuan-smart)
  - [1.4 Metrik Keberhasilan](#14-metrik-keberhasilan)
  - [1.5 Asumsi dan Batasan](#15-asumsi-dan-batasan)
    - [1.5.1 Asumsi](#151-asumsi)
    - [1.5.2 Batasan](#152-batasan)
  - [1.6 Risiko, Etika, dan Mitigasi](#16-risiko-etika-dan-mitigasi)
  - [1.7 Nilai Bisnis dan *Use-Case*](#17-nilai-bisnis-dan-use-case)
  - [1.8 Pemetaan *Stakeholder* – Data](#18-pemetaan-stakeholder--data)
- **[BAB II: *DATA UNDERSTANDING*](#bab-ii-data-understanding)**
  - [2.1 Sumber Data dan Lisensi](#21-sumber-data-dan-lisensi)
    - [2.1.1 Asal-usul dan Cara Pengumpulan Data](#211-asal-usul-dan-cara-pengumpulan-data)
    - [2.1.2 Lisensi dan Izin Penggunaan](#212-lisensi-dan-izin-penggunaan)
    - [2.1.3 Tingkat Kesiapan Data (*Data Readiness Level*)](#213-tingkat-kesiapan-data-data-readiness-level)
  - [2.2 *Data Dictionary* (Kamus Data)](#22-data-dictionary-kamus-data)
  - [2.3 Kualitas Data](#23-kualitas-data)
    - [2.3.1 Anomali G3 = 0 dan Keputusan Perlakuannya](#231-anomali-g3--0-dan-keputusan-perlakuannya)
  - [2.4 *Exploratory Data Analysis* (EDA)](#24-exploratory-data-analysis-eda)
    - [2.4.1 Distribusi Variabel Target](#241-distribusi-variabel-target)
    - [2.4.2 Distribusi Variabel Prediktor](#242-distribusi-variabel-prediktor)
    - [2.4.3 Hubungan Prediktor Numerik dengan G3](#243-hubungan-prediktor-numerik-dengan-g3)
    - [2.4.4 Hubungan Prediktor Kategorikal dengan G3](#244-hubungan-prediktor-kategorikal-dengan-g3)
    - [2.4.5 Ringkasan *Insight* EDA](#245-ringkasan-insight-eda)
  - [2.5 Representativitas dan Bias Sampel](#25-representativitas-dan-bias-sampel)
  - [2.6 Keputusan dan Implikasi bagi Fase *Data Preparation*](#26-keputusan-dan-implikasi-bagi-fase-data-preparation)
- **[BAB III: *DATA PREPARATION*](#bab-iii-data-preparation)**
  - [3.1 Pembersihan Data](#31-pembersihan-data)
  - [3.2 Transformasi Data](#32-transformasi-data)
  - [3.3 Rekayasa dan Seleksi Fitur](#33-rekayasa-dan-seleksi-fitur)
  - [3.4 Strategi *Split* dan Pencegahan *Data Leakage*](#34-strategi-split-dan-pencegahan-data-leakage)
- **[BAB IV: *MODELING*](#bab-iv-modeling)**
  - [4.1 *Baseline*](#41-baseline)
  - [4.2 Kandidat Model](#42-kandidat-model)
  - [4.3 Validasi dan *Hyperparameter Tuning*](#43-validasi-dan-hyperparameter-tuning)
- **[BAB V: *EVALUATION*](#bab-v-evaluation)**
  - [5.1 Hasil Metrik dan Perbandingan Model](#51-hasil-metrik-dan-perbandingan-model)
    - [5.1.1 Perbandingan Kinerja Model](#511-perbandingan-kinerja-model)
    - [5.1.2 Skenario Penggunaan dan Analisis Sensitivitas](#512-skenario-penggunaan-dan-analisis-sensitivitas)
    - [5.1.3 Faktor yang Paling Berpengaruh](#513-faktor-yang-paling-berpengaruh)
  - [5.2 Interpretasi Hasil dalam Konteks *Stakeholder*](#52-interpretasi-hasil-dalam-konteks-stakeholder)
  - [5.3 Analisis Error, *Fairness*, dan *Robustness*](#53-analisis-error-fairness-dan-robustness)
    - [5.3.1 Pada Kasus Apa Model Salah](#531-pada-kasus-apa-model-salah)
    - [5.3.2 Keadilan antar Kelompok dan Uji Ablasi](#532-keadilan-antar-kelompok-dan-uji-ablasi)
    - [5.3.3 *Robustness*](#533-robustness)
  - [5.4 *Cost–Benefit*](#54-costbenefit)
- **[BAB VI: KESIMPULAN DAN SARAN](#bab-vi-kesimpulan-dan-saran)**
  - [6.1 Kesimpulan](#61-kesimpulan)
  - [6.2 Keterbatasan](#62-keterbatasan)
  - [6.3 Saran](#63-saran)
- **[DAFTAR PUSTAKA](#daftar-pustaka)**
- **[LAMPIRAN](#lampiran)**
  - [Lampiran A. *Repository* dan Panduan Menjalankan](#lampiran-a-repository-dan-panduan-menjalankan)
    - [A.1 Struktur Portofolio](#a1-struktur-portofolio)
    - [A.2 Notebook yang Dapat Dijalankan Ulang](#a2-notebook-yang-dapat-dijalankan-ulang)
    - [A.3 Konfigurasi Eksperimen dan Validasi Data](#a3-konfigurasi-eksperimen-dan-validasi-data)
    - [A.4 Hubungan Notebook dan *Pipeline* Skrip](#a4-hubungan-notebook-dan-pipeline-skrip)
    - [A.5 Lingkungan dan Dependensi](#a5-lingkungan-dan-dependensi)
    - [A.6 Prosedur Menjalankan Ulang](#a6-prosedur-menjalankan-ulang)
    - [A.7 Artefak Keluaran](#a7-artefak-keluaran)
    - [A.8 Rencana *Deployment*](#a8-rencana-deployment)
    - [A.9 Catatan Penggunaan dan Batasan](#a9-catatan-penggunaan-dan-batasan)
    - [A.10 Skrip Analisis Tambahan untuk Bab V](#a10-skrip-analisis-tambahan-untuk-bab-v)
  - [Lampiran B. Kontribusi Anggota](#lampiran-b-kontribusi-anggota)

# BAB I: *BUSINESS UNDERSTANDING*

## 1.1 Latar Belakang dan Pernyataan Masalah

Kegagalan siswa pada mata pelajaran inti merupakan persoalan pendidikan yang berdampak langsung pada kelanjutan studi. Cortez dan Silva (2008) mencatat bahwa tingkat kegagalan siswa di Portugal tergolong tinggi, khususnya pada Matematika dan Bahasa Portugis, dan mengusulkan pemanfaatan *Business Intelligence*/*Data Mining* untuk membantu sekolah. Tinjauan Romero dan Ventura (2020) menunjukkan bahwa penerapan *Educational Data Mining* dan *Learning Analytics* untuk memahami dan memprediksi capaian belajar telah menjadi bidang yang mapan.

Proyek ini mengikuti kerangka CRISP-DM (Wirth & Hipp, 2000) dan memakai *dataset* Student Performance dari UCI Machine Learning *Repository* (Cortez, 2008), khususnya berkas student-mat.csv (mata pelajaran Matematika; 395 siswa, 33 atribut). Nilai akhir (G3, skala 0–20) baru diketahui pada akhir tahun ajaran, padahal intervensi akademik hanya efektif bila dilakukan lebih awal. Nilai periode 1 (G1) dan periode 2 (G2) memang sangat berkorelasi dengan G3 (pada data sampel r = 0,80 dan r = 0,91), dan Cortez dan Silva (2008) melaporkan bahwa akurasi prediksi yang baik tercapai bila G1 dan/atau G2 tersedia. Namun, prediktor tersebut hanya tersedia setelah proses belajar berjalan sehingga nilai praktisnya untuk deteksi dini rendah. Proyek ini sengaja mengecualikan G1 dan G2 dan hanya memakai atribut demografis, sosial, keluarga, dan sekolah.

Berdasarkan latar belakang tersebut, permasalahan utamanya adalah sekolah belum memiliki cara sistematis untuk memperkirakan siswa mana yang berpotensi memperoleh nilai akhir Matematika rendah sebelum penilaian berjalan, sehingga bimbingan tambahan dialokasikan secara reaktif dan terlambat. Pada data sampel, 130 dari 395 siswa (32,9%) memperoleh G3 di bawah 10.

Rumusan pertanyaan penelitian:

1.  Seberapa baik G3 dapat diprediksi dengan model regresi tanpa menggunakan G1 dan G2?

2.  Atribut apa yang paling berpengaruh terhadap prediksi G3?

3.  Dapatkah prediksi tersebut dipakai untuk menandai siswa berisiko (G3 \< 10) dengan tingkat deteksi yang dapat diterima, dan berapa harga yang harus dibayar dalam bentuk peringatan keliru?

Proyek ini berfokus pada hubungan statistik dan kemampuan prediksi. Hasil analisis tidak dipakai untuk menyimpulkan hubungan sebab-akibat maupun untuk menilai atau melabeli siswa secara individual.

## 1.2 *Stakeholder*

*Stakeholder* adalah pihak yang berkepentingan terhadap hasil proyek atau berpotensi memanfaatkannya dalam kegiatan pembelajaran dan pengambilan keputusan. Tabel berikut memuat peran, kebutuhan, dan cara masing-masing memanfaatkan keluaran model.

| *Stakeholder*                        | Peran                      | Kebutuhan                                                       | Pemanfaatan keluaran model                         |
|--------------------------------------|----------------------------|-----------------------------------------------------------------|----------------------------------------------------|
| Guru Matematika                      | Pengguna utama             | Mengetahui siswa yang perlu perhatian sejak awal                | Daftar prioritas siswa untuk pendampingan di kelas |
| Wali kelas dan guru bimbingan        | Pengguna utama             | Memutuskan siswa yang perlu konseling atau intervensi           | Penapisan awal sebelum asesmen manusia             |
| Kepala sekolah/manajemen             | Pengambil keputusan        | Mengalokasikan jam bimbingan dan anggaran secara efisien        | Estimasi jumlah siswa berisiko per angkatan        |
| Siswa                                | Subjek data                | Dukungan tepat waktu tanpa stigma dan tanpa penyalahgunaan data | Menerima bantuan; datanya dilindungi               |
| Orang tua/wali                       | Subjek data tidak langsung | Informasi dini dan transparan tentang risiko akademik anak      | Dasar komunikasi sekolah dan keluarga              |
| Otoritas pendidikan/pengawas sekolah | Pemangku kebijakan         | Memantau tingkat kegagalan dan efektivitas program              | Wawasan agregat pada tingkat kebijakan             |
| Tim data science (penyusun laporan)  | Pelaksana                  | Model yang valid, dapat direproduksi, dan terdokumentasi        | Pembangun dan pemelihara model                     |

*Stakeholder* tersebut adalah calon pengguna atau pihak yang berpotensi berkepentingan. Penyebutannya tidak menunjukkan adanya kerja sama resmi dengan sekolah atau institusi mana pun.

## 1.3 Tujuan (SMART)

Tujuan dirumuskan dengan kriteria SMART (Doran, 1981) agar dapat diukur dan diverifikasi pada akhir proyek. Tabel berikut memuat empat tujuan beserta penjabaran lima unsurnya.

| Tujuan                       | Specific                                                                                   | Measurable                                                                                           | Achievable                                                         | Relevant                                    | Time-bound                                                                              |
|------------------------------|--------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------------------------------|-----------------------------------------------------------------------------------------|
| T1. Model prediksi G3        | Membangun model regresi untuk G3 tanpa G1 dan G2                                           | RMSE ≤ 4,00 dan R² ≥ 0,20 pada validasi silang 5-fold berulang, lebih baik dari *baseline* rata-rata | Pemeriksaan awal menunjukkan RMSE ≈ 3,80 dan R² ≈ 0,30 (lihat 1.4) | Menjawab kebutuhan deteksi dini             | Selesai pada fase *Modeling* sebelum tenggat UAS                                        |
| T2. Penapisan siswa berisiko | Mengubah prediksi G3 menjadi penanda siswa berisiko (G3 \< 10)                             | *Recall* ≥ 0,70 pada ambang peringatan prediksi G3 \< 11; *precision* dilaporkan                     | Pemeriksaan awal: *recall* ≈ 0,74 dan *precision* ≈ 0,44           | Menjawab kebutuhan guru dan wali kelas      | Dievaluasi pada fase *Evaluation*, sebelum tenggat UAS                                  |
| T3. Faktor berpengaruh       | Mengidentifikasi atribut paling berpengaruh                                                | Minimal 5 atribut dengan *permutation importance* konsisten pada validasi silang berulang            | Model berbasis pohon menyediakan ukuran kepentingan fitur          | Memberi arah intervensi, bukan klaim kausal | Fase *Modeling* dan *Evaluation*                                                        |
| T4. Laporan UTS              | Menyelesaikan *Business Understanding*, *Data Understanding*, Daftar Pustaka, dan Lampiran | 16 butir rubrik penilaian terpenuhi                                                                  | *Dataset* sudah tersedia dan dieksplorasi                          | Syarat penilaian UTS                        | Tugas diberikan 5 Oktober 2026, dikumpulkan paling lambat 30 Oktober 2026 melalui Spada |

Secara ringkas, proyek bertujuan membangun dan mengevaluasi model regresi untuk memprediksi G3 tanpa G1 dan G2, menandai siswa berisiko dari hasil prediksi, serta mengidentifikasi atribut yang paling berpengaruh.

## 1.4 Metrik Keberhasilan

Metrik keberhasilan digunakan untuk menilai apakah tujuan tercapai dan apakah model memberi hasil yang memadai. Karena G3 bersifat numerik (skala 0–20), pendekatan utama adalah regresi, dilengkapi metrik klasifikasi turunan untuk skenario penapisan siswa berisiko.

| Kategori         | Metrik                                                                                     | Target                        | Keterangan                                                                       |
|------------------|--------------------------------------------------------------------------------------------|-------------------------------|----------------------------------------------------------------------------------|
| Akurasi regresi  | RMSE                                                                                       | ≤ 4,00 (skala 0–20)           | Pembanding utama; *baseline* rata-rata ≈ 4,57                                    |
| Akurasi regresi  | MAE                                                                                        | ≤ 3,20                        | Mudah ditafsirkan guru: rata-rata selisih poin                                   |
| Daya jelaskan    | R²                                                                                         | ≥ 0,20                        | Dihitung pada data lipatan uji, bukan data latih                                 |
| Penapisan risiko | *Recall* kelas G3 \< 10                                                                    | ≥ 0,70                        | Menekan siswa berisiko yang terlewat                                             |
| Penapisan risiko | *Precision*                                                                                | Dilaporkan (indikatif ≥ 0,40) | Menggambarkan beban peringatan keliru                                            |
| Keadilan         | Rasio RMSE terbesar terhadap terkecil antar kelompok (jenis kelamin, sekolah, tipe alamat) | ≤ 1,25                        | Dilaporkan dengan interval kepercayaan karena kelompok sekolah MS hanya 46 siswa |
| Stabilitas       | Simpangan baku RMSE antar lipatan                                                          | Dilaporkan                    | Indikator risiko *overfitting*                                                   |

RMSE dan MAE dipilih karena keduanya dinyatakan dalam satuan yang sama dengan nilai (poin pada skala 0–20) sehingga mudah ditafsirkan guru; RMSE memberi penalti lebih besar pada kesalahan besar, sedangkan MAE menunjukkan rata-rata selisih. R² dipakai sebagai pelengkap untuk melihat seberapa besar variasi G3 yang dijelaskan model. *Recall* dan *precision* dipakai karena biaya siswa berisiko yang terlewat berbeda dengan biaya peringatan keliru.

Bukti awal kelayakan. Pemeriksaan cepat dengan validasi silang 5-fold (pra-pemrosesan *one-hot encoding* dan standardisasi, tanpa G1 dan G2, tanpa penalaan hiperparameter) menghasilkan hasil berikut.

| Model                | RMSE | R²    |
|----------------------|------|-------|
| *Baseline* rata-rata | 4,57 | -0,01 |
| *Ridge Regression*   | 4,38 | 0,06  |
| *Random Forest*      | 3,80 | 0,30  |

Pada *Random Forest*, MAE ≈ 2,94. Bila siswa dengan prediksi G3 \< 11 ditandai berisiko, rata-rata tiga kali pengulangan menghasilkan *recall* ≈ 0,74 dan *precision* ≈ 0,44. Angka ini bersifat pendahuluan; seluruh model akan dibangun ulang secara formal pada fase *Modeling*, dan target di atas tidak akan diubah berdasarkan hasil akhir. Catatan kritis: R² ≈ 0,30 berarti sekitar 70% variasi G3 tidak dijelaskan oleh atribut yang tersedia, sehingga model ini tepat dipandang sebagai alat penapisan kasar, bukan penentu keputusan.

## 1.5 Asumsi dan Batasan

### 1.5.1 Asumsi

1.  Atribut pada student-mat.csv mencerminkan kondisi siswa dengan akurat; sebagian atribut merupakan data kuesioner yang dilaporkan sendiri.

2.  G3 pada skala 0–20 dengan nilai 10 sebagai ambang kelulusan; ambang ini adalah asumsi kerja proyek, bukan ketentuan resmi yang diverifikasi.

3.  Pola hubungan atribut dan G3 pada dua sekolah sampel cukup stabil untuk dipelajari model.

4.  Seluruh atribut non-nilai yang dipakai diasumsikan sudah tersedia pada saat prediksi dini dilakukan.

### 1.5.2 Batasan

1.  Ukuran data kecil (395 baris) dan terpusat pada satu sekolah (GP = 349 siswa atau 88,4%; MS = 46 siswa).

2.  Data hanya mencakup mata pelajaran Matematika dan bersifat potret satu waktu (*cross-sectional*) dari dua sekolah di Portugal; generalisasi ke sekolah atau periode lain tidak dijamin.

3.  Atribut absences adalah jumlah ketidakhadiran sepanjang periode pencatatan, sehingga ketersediaannya pada saat prediksi dini perlu dikaji ulang pada fase *Data Preparation* agar tidak terjadi kebocoran informasi waktu. Pertimbangan serupa berlaku untuk failures.

4.  Terdapat 38 siswa (9,6%) dengan G3 = 0, dan seluruhnya memiliki absences = 0. Pola ini patut diduga merupakan siswa yang tidak mengikuti penilaian akhir atau tercatat khusus, bukan nilai yang sesungguhnya; penanganannya akan diputuskan pada *Data Understanding* dan *Data Preparation*.

5.  Model bersifat prediktif-asosiatif, tidak kausal. Hasil *importance* tidak boleh ditafsirkan sebagai penyebab.

## 1.6 Risiko, Etika, dan Mitigasi

Proyek yang memprediksi capaian siswa berpotensi menimbulkan risiko metodologis, etis, dan legal. Risiko tersebut diidentifikasi sejak awal bersama strategi mitigasinya.

| Risiko                              | Penjelasan                                                                                                                                                                                                                                                                                                                 | Mitigasi                                                                                                                                                                         |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bias dan diskriminasi               | Atribut seperti jenis kelamin, usia, tipe alamat, pendidikan dan pekerjaan orang tua dapat menjadi proksi status sosial. Kizilcec dan Lee (2020) menunjukkan bias dapat muncul pada pengukuran, pembelajaran model, dan tindakan yang diambil.                                                                             | Audit galat per kelompok; uji ablasi tanpa atribut sensitif; atribut keluarga tidak dijadikan dasar keputusan individu; dokumentasikan hasil                                     |
| Stigma dan self-fulfilling prophecy | Label berisiko dapat menurunkan ekspektasi guru dan kepercayaan diri siswa                                                                                                                                                                                                                                                 | Label hanya dipakai internal oleh guru dan konselor; tidak ditampilkan ke siswa sebagai vonis                                                                                    |
| Penyalahgunaan keluaran             | Prediksi dipakai untuk menilai, menaikkan kelas, atau menyeleksi siswa                                                                                                                                                                                                                                                     | Ditegaskan sebagai alat bantu keputusan; keputusan akhir tetap pada manusia                                                                                                      |
| Privasi dan aspek legal             | Data berisi informasi sensitif anak (konsumsi alkohol, status hubungan, kondisi keluarga); sebagian besar siswa berusia 15–17 tahun (284 dari 395). *Dataset* tidak memuat identitas langsung dan berlisensi CC BY 4.0 (wajib atribusi). Jika diterapkan di sekolah di Uni Eropa, berlaku GDPR (Regulation (EU) 2016/679). | Atribusi sumber; minimisasi data (Pasal 5 GDPR); penilaian dampak perlindungan data (Pasal 35); batasan keputusan otomatis (Pasal 22); tidak menggabungkan dengan data identitas |
| Kebocoran data dan *overfitting*    | Sampel kecil, ketersediaan waktu absences, dan anomali G3 = 0 dapat membuat metrik terlalu optimistis                                                                                                                                                                                                                      | Validasi silang berulang atau nested CV; semua transformasi dipasang di dalam lipatan; G1 dan G2 dikecualikan                                                                    |
| Representativitas                   | Hanya dua sekolah, satu mata pelajaran, periode lama                                                                                                                                                                                                                                                                       | Klaim dibatasi pada konteks *dataset*; bias sampel dibahas pada *Data Understanding*                                                                                             |
| Peringatan keliru dan terlewat      | Siswa berisiko yang tidak terdeteksi tidak mendapat bantuan; peringatan keliru memboroskan sumber daya                                                                                                                                                                                                                     | Target *recall* eksplisit; analisis biaya-manfaat pada fase *Evaluation*                                                                                                         |

Risiko metodologis ditangani pada fase *Data Preparation* dan *Modeling*, sedangkan risiko etis ditangani melalui cara hasil disajikan dan dibatasi penggunaannya.

## 1.7 Nilai Bisnis dan *Use-Case*

Nilai praktis utama proyek ini adalah menyediakan alat bantu berbasis data bagi sekolah untuk mengenali siswa yang berpotensi memperoleh nilai akhir Matematika rendah sebelum nilai periode 1 dan 2 tersedia. Alur penggunaannya: atribut siswa yang sudah dimiliki sekolah dimasukkan ke model, model menghasilkan perkiraan G3, lalu siswa dengan perkiraan di bawah ambang peringatan (G3 \< 11) masuk daftar tinjauan yang dinilai manual oleh guru dan konselor.

Use case yang direncanakan meliputi:

1.  Penapisan dini siswa berisiko**.** Perkiraan G3 digunakan untuk menandai siswa yang perlu diperhatikan di awal tahun ajaran, sebelum G1 dan G2 diketahui.

2.  Prioritas bimbingan tambahan. Daftar hasil penapisan membantu guru dan wali kelas menentukan siswa yang didahulukan untuk bimbingan atau kelas tambahan, sehingga sumber daya yang terbatas tidak dibagi secara acak.

3.  Pemahaman faktor yang berasosiasi dengan G3. Hasil *permutation importance* menjadi bahan diskusi guru dan manajemen tentang atribut siswa yang paling terkait dengan nilai akhir, tanpa menyimpulkan sebab-akibat.

4.  Gambaran agregat untuk perencanaan. Proporsi siswa berisiko per angkatan (32,9% pada data sampel) dapat dipakai kepala sekolah dan otoritas pendidikan sebagai masukan perencanaan program.

5.  Pengembangan portofolio Data Science. Notebook, skrip, dan dokumentasi yang dapat dijalankan ulang menjadi bukti penerapan alur CRISP-DM.

Manfaat di atas merupakan potensi penggunaan hasil proyek, bukan jaminan bahwa intervensi yang dilakukan akan menaikkan nilai siswa. Keluaran model berfungsi sebagai alat bantu keputusan, sedangkan keputusan akhir tetap berada pada guru dan konselor.

## 1.8 Pemetaan *Stakeholder* – Data

Pemetaan sumber per variabel merupakan interpretasi penyusun laporan; Cortez dan Silva (2008) hanya menyebut bahwa data berasal dari laporan sekolah dan kuesioner.

| *Stakeholder* / sumber           | Variabel pada student-mat.csv                                                                                                          | *Insight* yang dibutuhkan                                                    | Status dalam proyek                                                                 |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Siswa (kuesioner dan profil)     | sex, age, address, reason, traveltime, studytime, activities, nursery, higher, internet, romantic, freetime, goout, Dalc, Walc, health | Kebiasaan belajar, aktivitas, dan kondisi pribadi yang berasosiasi dengan G3 | Fitur; sex, age, romantic, Dalc, Walc, dan health ditinjau sebagai atribut sensitif |
| Orang tua/wali                   | famsize, Pstatus, Medu, Fedu, Mjob, Fjob, guardian, famsup, famrel                                                                     | Peran dukungan keluarga terhadap capaian                                     | Fitur; Medu, Fedu, Mjob, Fjob diaudit sebagai proksi status sosial                  |
| Sekolah dan guru                 | school, failures, schoolsup, paid, absences                                                                                            | Riwayat akademik dan dukungan belajar tambahan                               | Fitur; ketersediaan waktu failures dan absences diverifikasi                        |
| Sekolah dan guru (nilai periode) | G1, G2                                                                                                                                 | Nilai awal asesmen                                                           | Dikecualikan dari model                                                             |
| Sekolah dan guru (nilai akhir)   | G3                                                                                                                                     | Hasil yang ingin diprediksi                                                  | Variabel target                                                                     |

# BAB II: *DATA UNDERSTANDING*

## 2.1 Sumber Data dan Lisensi

### 2.1.1 Asal-usul dan Cara Pengumpulan Data

Data yang dipakai merupakan data terbuka (*open data*) berupa *dataset* *Student Performance* yang disusun Cortez dan Silva (2008) dan didonasikan ke UCI Machine Learning *Repository* pada 26 November 2014 (Cortez, 2008; DOI 10.24432/C5TG7T). Menurut dokumentasi penyedia, data memotret capaian siswa pendidikan menengah pada dua sekolah di Portugal, yaitu Gabriel Pereira (GP) dan Mousinho da Silveira (MS). Informasi diperoleh dari laporan sekolah (nilai dan kehadiran) dan kuesioner siswa. Tersedia dua berkas, yaitu mata pelajaran Matematika (*student-mat.csv*) dan Bahasa Portugis (*student-por.csv*); proyek ini hanya memakai berkas Matematika.

Karena data diambil langsung dari satu sumber tanpa penggabungan atau pembangkitan data sintetis, proyek ini tidak memerlukan prosedur kurasi lintas sumber maupun metodologi generasi data. Ringkasan identitas berkas yang dipakai disajikan pada Tabel 2.1 agar pemeriksaan ulang dapat dilakukan dengan mencocokkan nilai *checksum*.

**Tabel 2.1** Identitas berkas data yang digunakan

| **Atribut** | **Keterangan** |
|---|---|
| Berkas | student-mat.csv (Matematika), pemisah titik koma (;) |
| Ukuran | 395 baris (siswa) × 33 kolom; 56.993 byte |
| SHA-256 | e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80 |
| Sumber asli | Cortez, P. (2008). Student Performance [*Dataset*]. UCI Machine Learning *Repository*. https://doi.org/10.24432/C5TG7T |
| Rujukan metodologis | Cortez & Silva (2008), FUBUTEC 2008, hlm. 5–12 |
| Unit analisis | Satu baris mewakili satu siswa pada mata pelajaran Matematika |
| Tipe pengumpulan | Laporan sekolah dan kuesioner (sebagian atribut dilaporkan sendiri oleh siswa) |

Catatan: pemetaan atribut ke sumber (sekolah atau kuesioner) pada Bab I (Subbab 1.8) merupakan interpretasi penyusun, karena dokumentasi penyedia tidak merinci sumber tiap variabel.

### 2.1.2 Lisensi dan Izin Penggunaan

*Dataset* dirilis dengan lisensi Creative Commons Attribution 4.0 International (CC BY 4.0), yang membolehkan pembagian dan adaptasi data untuk tujuan apa pun selama pemberian atribusi dipenuhi. Atribusi dalam laporan ini dipenuhi melalui sitasi Cortez (2008) dan Cortez dan Silva (2008) pada Daftar Pustaka. Penggunaan untuk tugas akademik dan prototipe analitik berada dalam cakupan lisensi tersebut.

Dua catatan perlu dicatat. Pertama, berkas tidak memuat identitas langsung (nama, nomor induk, atau kontak), tetapi memuat gabungan atribut kuasi-identitas seperti sekolah, usia, jenis kelamin, tipe alamat, dan pekerjaan orang tua; risiko identifikasi ulang rendah namun tidak nol, sehingga data tidak akan digabung dengan sumber lain. Kedua, dokumentasi yang tersedia tidak menjelaskan mekanisme persetujuan orang tua atau persetujuan etik pengumpulan data, dan hal ini tidak dapat diverifikasi oleh penyusun.

### 2.1.3 Tingkat Kesiapan Data (*Data Readiness Level*)

Kesiapan data dinilai dengan kerangka *Data Readiness Levels* dari Lawrence (2017) yang membedakan tiga pita: Band C (aksesibilitas), Band B (kebenaran dan representasi data), dan Band A (kesesuaian data dengan pertanyaan yang diajukan). Hasil penilaian disajikan pada Tabel 2.2.

**Tabel 2.2** Penilaian tingkat kesiapan data

| **Band** | **Pertanyaan kunci** | **Penilaian** | **Dasar penilaian** |
|---|---|---|---|
| C | Apakah data dapat diakses, dibaca, dan dipakai secara sah? | Terpenuhi | Berkas CSV terbuka dengan DOI dan lisensi CC BY 4.0; seluruh 395 baris terbaca tanpa galat |
| B | Apakah data setia pada fenomena yang diwakilinya dan representasinya diketahui? | Terpenuhi sebagian | Tidak ada nilai kosong atau duplikat, tetapi sebagian atribut dilaporkan sendiri, arti G3 = 0 tidak terdokumentasi, saat pengukuran absences dan failures tidak dinyatakan, dan metode penarikan sampel tidak dijelaskan |
| A | Apakah data cukup menjawab pertanyaan penelitian? | Bersyarat | Cukup untuk prototipe prediksi dini bila G1 dan G2 dikecualikan; belum cukup untuk klaim yang berlaku umum karena hanya dua sekolah |

Dengan demikian *dataset* berada pada Band B tahap awal: layak untuk eksplorasi dan pembangunan prototipe, tetapi belum layak dipakai sebagai dasar keputusan operasional tanpa validasi pada data sekolah yang akan menjadi sasaran penerapan.

## 2.2 *Data Dictionary* (Kamus Data)

*Dataset* terdiri atas 395 observasi dan 33 variabel: 17 variabel bertipe teks (biner atau nominal) dan 16 variabel bertipe bilangan bulat, termasuk tiga variabel nilai (G1, G2, G3). Kamus data lengkap disajikan pada Tabel 2.3. Kolom Peran menunjukkan pemakaian variabel dalam proyek sesuai rancangan pada Bab I. Variabel yang diberi tanda (S) ditinjau sebagai atribut sensitif dan (P) sebagai calon proksi status sosial, sehingga akan diaudit pada fase *Evaluation*.

**Tabel 2.3** Kamus data student-mat.csv

| **Variabel** | **Deskripsi** | **Tipe** | **Nilai / satuan** | **Peran** |
|---|---|---|---|---|
| school | Sekolah siswa | Biner | GP, MS | Fitur |
| sex | Jenis kelamin | Biner | F, M | Fitur (S) |
| age | Usia | Numerik diskrit | 15–22 tahun | Fitur (S) |
| address | Tipe alamat rumah | Biner | U (perkotaan), R (perdesaan) | Fitur |
| famsize | Ukuran keluarga | Biner | LE3 (≤ 3), GT3 (> 3) anggota | Fitur |
| Pstatus | Status tinggal orang tua | Biner | T (bersama), A (terpisah) | Fitur |
| Medu | Pendidikan ibu | Ordinal | 0 = tidak ada; 1 = SD; 2 = kelas 5–9; 3 = menengah atas; 4 = pendidikan tinggi | Fitur (P) |
| Fedu | Pendidikan ayah | Ordinal | Sama dengan Medu | Fitur (P) |
| Mjob | Pekerjaan ibu | Nominal | teacher, health, services, at_home, other | Fitur (P) |
| Fjob | Pekerjaan ayah | Nominal | teacher, health, services, at_home, other | Fitur (P) |
| reason | Alasan memilih sekolah | Nominal | course, home, reputation, other | Fitur |
| guardian | Wali utama | Nominal | mother, father, other | Fitur |
| traveltime | Waktu tempuh rumah–sekolah | Ordinal | 1 = < 15 mnt; 2 = 15–30; 3 = 30–60; 4 = > 60 mnt | Fitur |
| studytime | Waktu belajar mingguan | Ordinal | 1 = < 2 jam; 2 = 2–5; 3 = 5–10; 4 = > 10 jam | Fitur |
| failures | Jumlah kegagalan kelas sebelumnya | Numerik diskrit | 0–3 (3 berarti 3 atau lebih) | Fitur; ketersediaan waktu diverifikasi |
| schoolsup | Bimbingan tambahan dari sekolah | Biner | yes, no | Fitur |
| famsup | Dukungan belajar dari keluarga | Biner | yes, no | Fitur |
| paid | Les berbayar pada mata pelajaran ini | Biner | yes, no | Fitur |
| activities | Kegiatan ekstrakurikuler | Biner | yes, no | Fitur |
| nursery | Pernah mengikuti pendidikan prasekolah | Biner | yes, no | Fitur |
| higher | Ingin melanjutkan ke pendidikan tinggi | Biner | yes, no | Fitur |
| internet | Akses internet di rumah | Biner | yes, no | Fitur |
| romantic | Menjalin hubungan romantis | Biner | yes, no | Fitur (S) |
| famrel | Kualitas hubungan keluarga | Ordinal | 1 (sangat buruk) – 5 (sangat baik) | Fitur |
| freetime | Waktu luang sepulang sekolah | Ordinal | 1 (sangat sedikit) – 5 (sangat banyak) | Fitur |
| goout | Frekuensi bergaul/keluar bersama teman | Ordinal | 1 (sangat jarang) – 5 (sangat sering) | Fitur |
| Dalc | Konsumsi alkohol hari kerja | Ordinal | 1 (sangat rendah) – 5 (sangat tinggi) | Fitur (S) |
| Walc | Konsumsi alkohol akhir pekan | Ordinal | 1 (sangat rendah) – 5 (sangat tinggi) | Fitur (S) |
| health | Status kesehatan saat ini | Ordinal | 1 (sangat buruk) – 5 (sangat baik) | Fitur (S) |
| absences | Jumlah ketidakhadiran di sekolah | Numerik diskrit | 0–75 (teramati), satuan hari/sesi | Fitur; ketersediaan waktu diverifikasi |
| G1 | Nilai periode 1 | Numerik diskrit | 0–20 poin | Dikecualikan |
| G2 | Nilai periode 2 | Numerik diskrit | 0–20 poin | Dikecualikan |
| G3 | Nilai akhir Matematika | Numerik diskrit | 0–20 poin | **Target** |

Sumber: dokumentasi UCI Machine Learning *Repository* dan hasil pemeriksaan berkas oleh penyusun. Satuan absences tidak dinyatakan secara eksplisit oleh penyedia; rentang teramati 0–75 dipakai sebagai acuan.

Seluruh variabel ordinal tersimpan sebagai bilangan bulat dan akan diperlakukan sebagai numerik berurutan pada tahap pemodelan, sedangkan variabel nominal akan dikodekan *one-hot* di dalam *pipeline* agar tidak terjadi kebocoran dari data uji. Pada pemeriksaan rentang, seluruh nilai berada dalam batas yang didokumentasikan; pada failures, nilai maksimum teramati adalah 3 sehingga kategori tersebut berarti tiga kegagalan atau lebih.

## 2.3 Kualitas Data

Pemeriksaan kualitas mencakup nilai hilang, duplikasi, konsistensi format, kewajaran rentang, dan pencilan. Ringkasan hasil dan tindak lanjutnya disajikan pada Tabel 2.4.

**Tabel 2.4** Hasil pemeriksaan kualitas data

| **Aspek** | **Hasil pemeriksaan** | **Tindak lanjut** |
|---|---|---|
| Nilai hilang | 0 sel kosong dari 13.035 sel (395 × 33). Tidak ditemukan kode pengganti seperti 99 atau −1. Nilai 0 pada Medu (3 siswa) dan Fedu (2 siswa) adalah kategori sah (tidak berpendidikan). | Tidak diperlukan imputasi |
| Duplikasi | 0 baris duplikat penuh; 0 duplikat bila hanya 30 atribut non-nilai yang dibandingkan. | Tidak ada baris dibuang |
| Konsistensi format | Kolom G1 dan G2 tersimpan sebagai teks bertanda kutip pada seluruh 395 baris, sedangkan G3 tersimpan sebagai angka. Tidak memengaruhi isi, tetapi dapat memicu galat tipe pada pembacaan tertentu. | Konversi eksplisit ke bilangan bulat pada *pipeline* |
| Kewajaran rentang | Seluruh variabel ordinal berada pada 1–5 (atau 0–4 untuk Medu dan Fedu); nilai G1–G3 pada 0–20; usia 15–22. | Tidak ada koreksi |
| Pencilan absences | Sangat condong ke kanan (kemencengan 3,67). Dengan batas IQR 1,5× (20), terdapat 15 siswa (3,8%) di atas batas; nilai terbesar 75 dan 6 siswa ≥ 30. Nilai tersebut masih wajar sebagai jumlah ketidakhadiran. | Tidak dibuang; transformasi log(1 + x) atau pemotongan (*winsorizing*) diuji pada *Data Preparation* |
| Pencilan usia | 29 siswa (7,3%) berusia ≥ 19 tahun, termasuk satu siswa berusia 21 dan satu berusia 22 tahun. Pola ini konsisten dengan siswa yang pernah tinggal kelas. | Dipertahankan |
| Anomali target | 38 siswa (9,6%) memiliki G3 = 0 dan seluruhnya memiliki absences = 0 (lihat Subbab 2.3.1). | Dikendalikan melalui indikator g3_zero dan analisis dua pandangan |

### 2.3.1 Anomali G3 = 0 dan Keputusan Perlakuannya

Nilai G3 = 0 muncul pada 38 siswa (9,6%) dan menjadi satu-satunya temuan kualitas yang berdampak besar. Empat pola ditemukan. Pertama, seluruh 38 siswa memiliki absences = 0, sedangkan tidak satu pun dari 280 siswa dengan absences \> 0 memperoleh G3 = 0. Sebagai pembanding, 77 dari 357 siswa dengan G3 \> 0 (21,6%) juga memiliki absences = 0 sehingga pola ini bukan sekadar akibat banyaknya siswa tanpa ketidakhadiran. Kedua, 13 siswa di antaranya juga memiliki G2 = 0 dan semua siswa dengan G2 = 0 berakhir dengan G3 = 0, sedangkan 25 siswa lainnya sempat memperoleh G1 dan G2 pada rentang 4–10 sebelum G3 menjadi 0. Ketiga, kelompok ini lebih sering pernah gagal kelas (20 dari 38, atau 52,6%, dibanding 21,0% pada seluruh data) dan lebih sering berusia ≥ 18 tahun (17 dari 38, atau 44,7%, dibanding 28,1%). Keempat, G3 = 0 menyisakan jarak yang lebar dari nilai terendah berikutnya, yaitu 4.

Pola tersebut lebih sesuai dengan dugaan bahwa G3 = 0 menandai siswa yang tidak mengikuti penilaian akhir, putus sekolah, atau tidak tercatat, dengan ketidakhadiran yang juga tidak terisi, daripada menandai capaian belajar yang sesungguhnya nol. Dugaan ini bersifat hipotesis kerja karena dokumentasi penyedia tidak menjelaskan makna nilai tersebut, dan perlu dinyatakan sebagai keterbatasan.

Untuk menilai dampaknya terhadap pemodelan, dilakukan pemeriksaan sensitivitas awal memakai *Random Forest* (300 pohon) tanpa G1 dan G2, validasi silang 5-lipatan dengan tiga pengulangan, dan tanpa penalaan hiperparameter. Hasilnya pada Tabel 2.5.

**Tabel 2.5** Sensitivitas kinerja awal terhadap G3 = 0 dan atribut absences

| **Skenario** | **n** | **Simpangan baku G3 (*baseline* RMSE)** | **RMSE** | **R²** |
|---|---|---|---|---|
| A. Seluruh siswa, dengan absences | 395 | 4,58 | 3,88 | 0,28 |
| B. Seluruh siswa, tanpa absences | 395 | 4,58 | 4,35 | 0,10 |
| C. Tanpa G3 = 0, dengan absences | 357 | 3,23 | 2,92 | 0,18 |
| D. Tanpa G3 = 0, tanpa absences | 357 | 3,23 | 2,93 | 0,17 |

RMSE antar-n tidak dapat dibandingkan langsung karena sebaran G3 berbeda; pembanding yang wajar adalah *baseline* (simpangan baku) pada n yang sama dan R².

Dua temuan penting muncul. Pertama, ketika siswa G3 = 0 dikeluarkan, simpangan baku G3 turun dari 4,58 menjadi 3,23 dan proporsi G3 \< 10 turun dari 32,9% menjadi 25,8%, sehingga masalah prediksi menjadi lebih sulit dan hasil yang tampak baik pada seluruh data sebagian bersumber dari kelompok ini. Kedua, absences hanya berguna pada seluruh data (R² 0,28 dengan absences dibanding 0,10 tanpa absences) dan tidak menambah apa pun setelah G3 = 0 dikeluarkan (R² 0,18 dibanding 0,17). Artinya, kontribusi absences terutama berasal dari kemampuannya mengenali pola pencatatan siswa G3 = 0, bukan dari hubungan substantif antara ketidakhadiran dan capaian belajar.

Keputusan perlakuan. Siswa G3 = 0 tidak dibuang dan tidak diimputasi pada *dataset* utama karena mereka termasuk kelompok yang paling relevan bagi penapisan siswa berisiko, dan membuangnya akan membuat target *recall* tampak lebih mudah dicapai daripada kenyataan. Sebuah indikator g3_zero dibuat hanya untuk keperluan analisis (bukan fitur model). Seluruh evaluasi pada fase *Modeling* dan *Evaluation* dilaporkan pada dua pandangan: (i) seluruh data sebagai pandangan utama dan (ii) tanpa G3 = 0 sebagai analisis sensitivitas yang mengukur kemampuan model pada capaian belajar murni.

## 2.4 *Exploratory Data Analysis* (EDA)

### 2.4.1 Distribusi Variabel Target

Nilai akhir G3 memiliki rata-rata 10,42, median 11, dan simpangan baku 4,58 pada skala 0–20. Distribusinya condong ke kiri (kemencengan -0,73) dan tidak simetris: mayoritas nilai terkumpul pada 8–15 dengan modus 10 (56 siswa), sementara terdapat lonjakan terpisah pada G3 = 0 (Gambar 2.1). Sebanyak 130 siswa (32,9%) berada di bawah ambang 10; angka ini menjadi 25,8% bila G3 = 0 dikeluarkan. Distribusi dengan dua puncak seperti ini menunjukkan bahwa asumsi galat berdistribusi normal pada regresi linear kurang tepat, dan mendukung penggunaan model berbasis pohon serta metrik yang tahan terhadap sebaran tidak normal.

![Gambar 2.1 Distribusi nilai akhir (G3); warna merah menandai G3 = 0 dan abu-abu menandai G3 di bawah 10](gambar/image4.png)

**Gambar 2.1** Distribusi nilai akhir (G3); warna merah menandai G3 = 0 dan abu-abu menandai G3 di bawah 10

### 2.4.2 Distribusi Variabel Prediktor

Statistik deskriptif variabel numerik dan ordinal disajikan pada Tabel 2.6. Beberapa pola yang relevan bagi pemodelan adalah sebagai berikut.

**Tabel 2.6** Statistik deskriptif prediktor numerik dan ordinal (n = 395)

| **Variabel** | **Rata-rata** | **Simpangan baku** | **Min** | **Median** | **Maks** | **Kemencengan** |
|---|---|---|---|---|---|---|
| age | 16,70 | 1,28 | 15 | 17 | 22 | 0,47 |
| Medu | 2,75 | 1,09 | 0 | 3 | 4 | -0,32 |
| Fedu | 2,52 | 1,09 | 0 | 2 | 4 | -0,03 |
| traveltime | 1,45 | 0,70 | 1 | 1 | 4 | 1,61 |
| studytime | 2,04 | 0,84 | 1 | 2 | 4 | 0,63 |
| failures | 0,33 | 0,74 | 0 | 0 | 3 | 2,39 |
| famrel | 3,94 | 0,90 | 1 | 4 | 5 | -0,95 |
| freetime | 3,24 | 1,00 | 1 | 3 | 5 | -0,16 |
| goout | 3,11 | 1,11 | 1 | 3 | 5 | 0,12 |
| Dalc | 1,48 | 0,89 | 1 | 1 | 5 | 2,19 |
| Walc | 2,29 | 1,29 | 1 | 2 | 5 | 0,61 |
| health | 3,55 | 1,39 | 1 | 4 | 5 | -0,49 |
| absences | 5,71 | 8,00 | 0 | 4 | 75 | 3,67 |

1.  Konsumsi alkohol hari kerja (Dalc) sangat timpang: 276 siswa (69,9%) berada pada level 1, sedangkan level 4 dan 5 masing-masing hanya 9 siswa. Walc lebih tersebar (rata-rata 2,29).

2.  Riwayat kegagalan jarang: 312 siswa (79,0%) tidak pernah gagal kelas, sementara hanya 33 siswa (8,4%) yang pernah gagal dua kali atau lebih.

3.  Beberapa variabel biner sangat tidak seimbang: higher = yes pada 375 siswa (94,9%), Pstatus = T pada 354 (89,6%), dan schoolsup = yes hanya pada 51 siswa (12,9%). Kategori minoritas yang kecil (misalnya higher = no, n = 20) membuat estimasi pengaruhnya tidak stabil.

4.  Pekerjaan orang tua didominasi kategori other (ibu 35,7%, ayah 54,9%), sehingga informasi yang dibawa kategori tersebut kabur.

### 2.4.3 Hubungan Prediktor Numerik dengan G3

Hubungan diukur dengan korelasi peringkat Spearman karena G3 tidak berdistribusi normal dan sebagian besar prediktor bersifat ordinal. Karena sebaran G3 dipengaruhi kelompok G3 = 0, korelasi dihitung dua kali: pada seluruh siswa dan setelah G3 = 0 dikeluarkan (Gambar 2.2).

![Gambar 2.2 Korelasi Spearman antara prediktor numerik dan G3](gambar/image3.gif)

**Gambar 2.2** Korelasi Spearman antara prediktor numerik dan G3

Seluruh korelasi tergolong lemah hingga sedang (\|ρ\| \< 0,40). Prediktor terkuat adalah failures (ρ = -0,36), diikuti Medu (ρ = 0,23), Fedu (0,17), age (-0,17), dan goout (-0,17). Konsumsi alkohol (Dalc dan Walc) dan traveltime berasosiasi negatif lemah (ρ sekitar −0,10 hingga −0,12), studytime positif lemah (ρ = 0,11), sedangkan famrel, freetime, dan health tidak berasosiasi bermakna. Rendahnya seluruh korelasi konsisten dengan kinerja prediksi yang moderat pada pemeriksaan awal di Bab I.

Satu temuan yang mencolok adalah absences. Pada seluruh siswa korelasinya hampir nol (ρ = 0,02), tetapi setelah G3 = 0 dikeluarkan korelasinya menjadi -0,24 (p \< 0,001), artinya makin sering tidak hadir makin rendah nilainya. Gambar 2.3 menunjukkan penyebabnya: kelompok absences = 0 memiliki rata-rata G3 terendah (8,4) karena memuat seluruh siswa G3 = 0, padahal siswa absences = 0 dengan G3 \> 0 justru memiliki rata-rata tertinggi (12,6). Hubungan sebenarnya yang menurun tertutup oleh pola pencatatan G3 = 0.

![Gambar 2.3 Hubungan absences dengan G3: sebaran per siswa (kiri) dan rata-rata G3 per kelompok absences (kanan)](gambar/image1.gif)

**Gambar 2.3** Hubungan absences dengan G3: sebaran per siswa (kiri) dan rata-rata G3 per kelompok absences (kanan)

Antar-prediktor, kolinearitas yang relevan hanya terjadi pada Medu–Fedu (ρ = 0,63) dan Dalc–Walc (ρ = 0,64), serta goout–Walc (ρ = 0,39); pasangan lain di bawah 0,30. Pasangan tersebut tidak menjadi masalah bagi model berbasis pohon, tetapi perlu diperhatikan pada model linear terregularisasi dan pada penafsiran *permutation importance*, karena pentingnya fitur yang berkorelasi dapat terbagi di antara keduanya.

### 2.4.4 Hubungan Prediktor Kategorikal dengan G3

Perbedaan rata-rata G3 antar-kategori diuji dengan uji Mann–Whitney (dua kategori) atau Kruskal–Wallis (lebih dari dua kategori) (Kruskal & Wallis, 1952). Tabel 2.7 memuat variabel dengan perbedaan yang menonjol beserta sekolah sebagai pembanding; variabel lain (famsize, Pstatus, Fjob, reason, guardian, famsup, paid, activities, nursery, dan romantic) tidak menunjukkan perbedaan pada α = 0,05.

**Tabel 2.7** Perbandingan G3 antar-kategori pada variabel terpilih

| **Variabel** | **Kategori** | **n** | **Rata-rata G3** | **% G3 < 10** | **p (uji rank)** |
|---|---|---|---|---|---|
| failures | 0 | 312 | 11,25 | 25,0% | < 0,001 |
|  | ≥ 1 | 83 | 7,27 | 62,7% |  |
| higher | yes | 375 | 10,61 | 31,2% | < 0,001 |
|  | no | 20 | 6,80 | 65,0% |  |
| schoolsup | no | 344 | 10,56 | 31,1% | 0,003 |
|  | yes | 51 | 9,43 | 45,1% |  |
| Mjob | health | 34 | 12,15 | 20,6% | 0,003 |
|  | teacher | 58 | 11,05 | 32,8% |  |
|  | services | 103 | 11,02 | 28,2% |  |
|  | other | 141 | 9,82 | 37,6% |  |
|  | at_home | 59 | 9,15 | 37,3% |  |
| address | U (perkotaan) | 307 | 10,67 | 31,6% | 0,018 |
|  | R (perdesaan) | 88 | 9,51 | 37,5% |  |
| internet | yes | 329 | 10,62 | 31,6% | 0,032 |
|  | no | 66 | 9,41 | 39,4% |  |
| sex | M | 187 | 10,91 | 29,4% | 0,041 |
|  | F | 208 | 9,97 | 36,1% |  |
| school | GP | 349 | 10,49 | 32,4% | 0,200 |
|  | MS | 46 | 9,85 | 37,0% |  |

Uji dilakukan secara eksploratif pada 17 variabel kategorikal tanpa koreksi pengujian ganda; dengan koreksi Bonferroni (α ≈ 0,003) hanya higher dan failures yang secara jelas tetap bermakna. Nilai p dipakai sebagai petunjuk, bukan bukti.

![Gambar 2.4 Proporsi siswa dengan G3 < 10 pada beberapa variabel; garis putus-putus menunjukkan rata-rata keseluruhan (32,9%)](gambar/image6.png)

**Gambar 2.4** Proporsi siswa dengan G3 \< 10 pada beberapa variabel; garis putus-putus menunjukkan rata-rata keseluruhan (32,9%)

Beberapa temuan memerlukan penafsiran hati-hati. Siswa yang tidak berniat melanjutkan ke pendidikan tinggi (higher = no) memiliki risiko 65% dengan rata-rata G3 6,80, tetapi hanya berjumlah 20 siswa, dan 6 dari 20 di antaranya memiliki G3 = 0. Pada schoolsup, siswa yang menerima bimbingan tambahan justru bernilai lebih rendah (9,43 dibanding 10,56). Arah ini hampir pasti mencerminkan bimbingan yang diberikan kepada siswa yang sudah kesulitan (bukan bimbingan yang menurunkan nilai), sehingga contoh ini menegaskan batas penafsiran asosiatif pada Bab I. Pada jenis kelamin, siswa laki-laki bernilai lebih tinggi (10,91 dibanding 9,97), tetapi selisih ini melemah setelah G3 = 0 dikeluarkan (11,87 dibanding 11,21; p = 0,076), karena proporsi G3 = 0 lebih tinggi pada perempuan (11,1% dibanding 8,0%). Sekolah (GP dan MS) tidak berbeda nyata (p = 0,20).

### 2.4.5 Ringkasan *Insight* EDA

1.  Target tidak homogen. G3 = 0 membentuk kelompok tersendiri yang diduga merupakan siswa tidak ternilai, dan memengaruhi hampir semua analisis lain.

2.  Failures adalah sinyal paling konsisten. Risiko G3 \< 10 naik dari 25% (tanpa kegagalan) menjadi 52% (satu kali) dan 82% (dua kali), meskipun hanya 33 siswa pada kelompok dua kali atau lebih.

3.  Absences menyesatkan bila tidak dibersihkan. Hubungannya tersamar pada seluruh data dan baru terlihat setelah G3 = 0 dikeluarkan, sehingga ketersediaannya pada saat prediksi dini perlu dikaji.

4.  Latar belakang keluarga dan perilaku bergaul berasosiasi sedang. Pendidikan orang tua, pekerjaan ibu, dan goout berkaitan dengan G3, tetapi sekaligus merupakan atribut yang rawan menjadi proksi sosial sehingga diaudit pada fase *Evaluation*.

5.  Batas atas prediksi rendah. Tidak ada prediktor dengan \|ρ\| ≥ 0,40, sehingga model hanya cocok sebagai alat penapisan kasar, sejalan dengan catatan kritis pada Bab I.

## 2.5 Representativitas dan Bias Sampel

Representativitas dinilai terhadap populasi sasaran proyek, yaitu siswa sekolah menengah yang dapat memperoleh manfaat penapisan dini nilai Matematika. Hasil penilaian pada lima dimensi dirangkum pada Tabel 2.8, dan komposisi sampel ditampilkan pada Gambar 2.5.

![Gambar 2.5 Sebaran usia (kiri) serta proporsi alamat perdesaan dan siswa perempuan menurut sekolah (kanan)](gambar/image7.gif)

**Gambar 2.5** Sebaran usia (kiri) serta proporsi alamat perdesaan dan siswa perempuan menurut sekolah (kanan)

**Tabel 2.8** Penilaian representativitas dan bias sampel

| **Dimensi** | **Temuan** | **Dampak** | **Penanganan** |
|---|---|---|---|
| Komposisi sekolah | GP 349 siswa (88,4%), MS 46 siswa (11,6%). MS lebih tua (rata-rata 18,0 dibanding 16,5 tahun) dan lebih perdesaan (54% dibanding 18%). | Sekolah bercampur dengan usia dan alamat; model dapat memakai school sebagai proksi. Hasil lebih mewakili GP. | Laporkan kinerja per sekolah dengan interval kepercayaan; uji ablasi tanpa school |
| Usia | 284 siswa (71,9%) berusia 15–17; 29 siswa (7,3%) berusia ≥ 19 dengan G3 rata-rata 8,2 pada usia 19 tahun. | Siswa tua jarang dan cenderung pengulang; estimasi pada usia ≥ 20 (5 siswa) tidak dapat diandalkan. | Gabungkan usia ≥ 19 atau gunakan model tahan pencilan |
| Jenis kelamin | Perempuan 208 (52,7%), laki-laki 187 (47,3%): relatif seimbang. Rata-rata G3 perempuan 9,97 dan laki-laki 10,91. | Risiko galat prediksi yang berbeda antar-jenis kelamin. | Audit RMSE dan *recall* per jenis kelamin |
| Subkelompok kecil | higher = no (20), Pstatus = A (41), guardian = other (32), failures ≥ 2 (33), Medu = 0 (3). | Estimasi per kelompok tidak stabil dan audit keadilan berisiko menyesatkan. | Laporkan hanya kelompok dengan n ≥ 30; sisanya sebagai catatan |
| Waktu dan konteks | Data berasal dari sekitar tahun ajaran 2005–2006 pada dua sekolah di Portugal (Cortez & Silva, 2008); skala nilai, kurikulum, dan kondisi sosial berbeda dari sekolah di Indonesia. | Hasil tidak dapat digeneralisasi ke sekolah atau periode lain, termasuk konteks Indonesia. | Posisikan hasil sebagai prototipe metodologis dan sebutkan batasannya |
| Pengukuran | Alkohol, hubungan romantis, kesehatan, dan hubungan keluarga dilaporkan sendiri; G3 dinilai guru yang dapat berbeda antar-sekolah. Metode penarikan sampel tidak dijelaskan. | Bias pelaporan dan pengukuran; bias seleksi tidak dapat diperiksa. | Cantumkan sebagai asumsi dan keterbatasan |

Dengan demikian *dataset* layak untuk tujuan proyek ini (mengembangkan dan mengevaluasi alur CRISP-DM), tetapi tidak representatif untuk klaim populasional. Pernyataan temuan pada fase berikutnya dibatasi pada konteks *dataset*.

## 2.6 Keputusan dan Implikasi bagi Fase *Data Preparation*

Tabel 2.9 merangkum tindak lanjut atas tiga butir yang dibawa dari Bab I beserta keputusan yang diambil.

**Tabel 2.9** Keputusan atas butir lanjutan dari Bab I

| **Butir dari Bab I** | **Temuan *Data Understanding*** | **Keputusan** |
|---|---|---|
| Ketersediaan waktu absences dan failures | failures didefinisikan sebagai kegagalan kelas sebelumnya sehingga diasumsikan tersedia sebelum tahun ajaran dan merupakan prediktor terkuat. absences tidak memiliki keterangan waktu dan pola pencatatannya terkontaminasi G3 = 0 (Subbab 2.3.1); sumbangannya pada kinerja hilang setelah G3 = 0 dikeluarkan. | failures dipertahankan. absences dikeluarkan dari skenario utama (prediksi awal tahun) dan hanya diuji pada skenario tambahan "pertengahan periode". Asumsi failures perlu dinyatakan sebagai keterbatasan. |
| Perlakuan 38 observasi G3 = 0 | Seluruhnya absences = 0; diduga siswa tidak ternilai atau tercatat khusus. | Dipertahankan pada *dataset* utama, diberi indikator g3_zero (bukan fitur); hasil dilaporkan pada pandangan seluruh data dan tanpa G3 = 0. |
| Representativitas dan bias sampel | GP mendominasi (88,4%); MS lebih tua dan perdesaan; subkelompok kecil; konteks Portugal 2005–2006. | Audit per kelompok dengan batas n ≥ 30; uji ablasi tanpa school dan atribut sensitif; klaim dibatasi pada konteks *dataset*. |

Temuan di atas memberi beberapa masukan konkret bagi *pipeline* pada *Data Preparation*: (1) konversi eksplisit G1 dan G2 ke bilangan bulat lalu keduanya dikeluarkan dari fitur; (2) pembuatan indikator g3_zero untuk stratifikasi lipatan validasi dan analisis, bukan sebagai fitur; (3) pengodean *one-hot* untuk variabel nominal dan perlakuan numerik berurutan untuk variabel ordinal; (4) seluruh penskalaan dan pengodean dipasang di dalam lipatan untuk mencegah kebocoran; dan (5) validasi silang berulang yang distratifikasi pada kombinasi G3 \< 10 dan g3_zero, karena data tidak memiliki identitas kelompok maupun urutan waktu sehingga *grouped* atau *time-series split* tidak berlaku.

Implikasi terhadap Bab I. Target T1 dan metrik keberhasilan pada Bab I (RMSE ≤ 4,00 dan R² ≥ 0,20) ditetapkan berdasarkan pemeriksaan awal yang menghasilkan RMSE ≈ 3,80 dan R² ≈ 0,30. Hasil pada Tabel 2.5 menunjukkan bahwa pada seluruh data, kinerja yang setara dengan angka tersebut diperoleh bila absences ikut dipakai (RMSE 3,88; R² 0,28), sedangkan bila absences dikeluarkan sesuai keputusan di atas, hasilnya turun menjadi RMSE 4,35 dan R² 0,10. Target Bab I tidak diubah; kinerja pada kedua skenario dilaporkan terhadap target aslinya pada Subbab 5.2 dan 6.1.

# BAB III: *DATA PREPARATION*

## 3.1 Pembersihan Data

Pembersihan data mengikuti temuan kualitas pada Subbab 2.3 dan hasil EDA pada Subbab 2.4. Seluruh langkah dikerjakan pada salinan data sehingga berkas asli data/raw/student-mat.csv tidak berubah, dan *checksum* SHA-256 berkas diperiksa setiap kali skrip dijalankan (config.yaml dan src/common.py). Hasil pemeriksaan pada Notebook 01, Notebook 02, dan skrip src/train.py konsisten: tidak ada nilai kosong, tidak ada baris duplikat penuh, dan seluruh nilai G3 berada pada rentang 0–20. Jumlah baris karena itu tetap 395 sebelum dan sesudah pembersihan, sehingga pekerjaan utama pada tahap ini adalah mengambil keputusan perlakuan untuk dua temuan, yaitu kandidat *outlier* pada absences dan siswa dengan G3 = 0 (Tabel 3.1).

**Tabel 3.1** Kondisi data sebelum dan sesudah pembersihan

| **Aspek**                                                     | **Sebelum** | **Sesudah** | **Penanganan**                                                                                                          |
|---------------------------------------------------------------|-------------|-------------|-------------------------------------------------------------------------------------------------------------------------|
| Jumlah baris                                                  | 395         | 395         | Tidak ada baris yang dibuang                                                                                            |
| Jumlah kolom                                                  | 33          | 33          | Seleksi fitur dilakukan pada Subbab 3.3                                                                                 |
| Nilai kosong                                                  | 0           | 0           | Tidak ada yang perlu diimputasi; *imputer* median dan modus tetap dipasang pada *pipeline* Notebook 02 sebagai pengaman |
| Baris duplikat penuh                                          | 0           | 0           | Tidak ada yang dihapus                                                                                                  |
| G3 di luar rentang 0–20                                       | 0           | 0           | Tidak ada yang dihapus                                                                                                  |
| Kandidat *outlier* absences (aturan IQR, batas −12 sampai 20) | 15          | 15          | Dipertahankan; tidak dipangkas                                                                                          |
| Siswa dengan G3 = 0                                           | 38          | 38          | Dipertahankan; ditandai dengan indikator g3_zero untuk stratifikasi dan analisis                                        |

**Kandidat *outlier* absences.** Aturan IQR menandai 15 siswa dengan absences di atas 20; nilai terbesar adalah 75, 56, dan 54. Nilai tersebut tidak dihapus maupun dipangkas karena tidak ada bukti kesalahan input dan ketidakhadiran yang tinggi memang mungkin terjadi. Pengaruhnya juga terbatas: absences tidak dipakai pada skenario utama (Subbab 3.3), dan pada skenario pertengahan periode model utama berbasis pohon yang tidak peka terhadap besaran nilai ekstrem karena pemisahan simpulnya hanya bergantung pada urutan nilai.

**Siswa dengan G3 = 0.** Sesuai keputusan pada Subbab 2.3.1, 38 siswa (9,6%) ini tidak dibuang dan tidak diimputasi pada *dataset* utama karena mereka termasuk kelompok yang paling relevan bagi penapisan siswa berisiko. Pengeluaran 38 siswa tersebut hanya dilakukan sebagai analisis sensitivitas (Subbab 5.1.2 dan 5.3.3). Indikator g3_zero dipakai untuk membagi lipatan validasi dan menganalisis galat, bukan sebagai fitur model.

## 3.2 Transformasi Data

Seluruh transformasi dipasang di dalam *Pipeline* dan ColumnTransformer scikit-learn (Pedregosa dkk., 2011) agar parameternya hanya dipelajari dari data latih pada setiap lipatan. Tiga jenis perlakuan dipakai, yaitu kodifikasi untuk variabel kategorikal, standardisasi untuk variabel numerik dan ordinal, serta tidak mentransformasi target.

**Tabel 3.2** Transformasi menurut jenis variabel pada skenario utama

| **Jenis variabel**                                          | **Variabel**                                                                                                                                   | **Transformasi dan alasan**                                                                                                                 |
|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Kategorikal nominal (17 variabel)                           | school, sex, address, famsize, Pstatus, Mjob, Fjob, reason, guardian, schoolsup, famsup, paid, activities, nursery, higher, internet, romantic | *One-hot encoding* dengan handle_unknown="ignore"; menghasilkan 43 kolom biner. Kategori baru pada data uji menjadi vektor nol, bukan galat |
| Numerik dan ordinal (12 variabel; 13 bila absences dipakai) | age, Medu, Fedu, traveltime, studytime, failures, famrel, freetime, goout, Dalc, Walc, health                                                  | StandardScaler (rata-rata 0, simpangan baku 1). Skala ordinal 1–5 diperlakukan sebagai numerik berurutan, bukan di-one-hot                  |
| Target                                                      | G3                                                                                                                                             | Tidak ditransformasi (skala 0–20) agar RMSE dan MAE terbaca langsung dalam poin nilai                                                       |

Hasil transformasi pada skenario utama adalah matriks 55 kolom (43 kolom biner dan 12 kolom numerik) dari 29 variabel awal. Variabel ordinal tidak di-one-hot agar jumlah kolom tidak membengkak pada sampel yang hanya 395 baris; konsekuensinya jarak antar-tingkat dianggap sama, suatu asumsi yang tidak diuji. Standardisasi diperlukan oleh *Ridge Regression* karena penaltinya peka terhadap skala, sedangkan *Random Forest* tidak membutuhkannya; transformasi yang sama tetap dipakai untuk semua model agar *pipeline* seragam. Pada Notebook 02, imputasi median (numerik) dan modus (kategorikal) ditambahkan di depan transformasi, tetapi tidak berefek karena tidak ada nilai kosong.

## 3.3 Rekayasa dan Seleksi Fitur

Dari 33 variabel, 29 dipakai sebagai fitur pada skenario utama (prediksi awal tahun). Keputusan untuk setiap kelompok variabel dirangkum pada Tabel 3.3.

**Tabel 3.3** Keputusan seleksi fitur

| **Variabel**                                                | **Keputusan**                                                              | **Alasan**                                                                                                                                                                                                                    |
|-------------------------------------------------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| G3                                                          | Target                                                                     | Nilai akhir pada skala 0–20                                                                                                                                                                                                   |
| G1, G2                                                      | Dikeluarkan pada semua skenario                                            | Berkorelasi sangat kuat dengan G3 (r = 0,80 dan 0,91 pada data sampel) dan baru tersedia setelah proses belajar berjalan; memakainya mengubah tugas menjadi prediksi tengah periode dan menimbulkan kebocoran informasi waktu |
| absences                                                    | Dikeluarkan pada skenario utama; dipakai pada skenario pertengahan periode | Tidak memiliki keterangan waktu pencatatan, dan pola pencatatannya terkontaminasi G3 = 0 (Subbab 2.3.1 dan Tabel 2.5)                                                                                                         |
| failures                                                    | Dipertahankan                                                              | Diasumsikan tersedia sebelum tahun ajaran karena menghitung kegagalan kelas sebelumnya; asumsi ini belum diverifikasi dan dicatat sebagai keterbatasan                                                                        |
| 28 variabel lain (demografis, keluarga, sekolah, kebiasaan) | Dipertahankan                                                              | Diasumsikan tersedia sebelum penilaian periode pertama                                                                                                                                                                        |
| risk (G3 \< 10) dan g3_zero (G3 = 0)                        | Hanya label analisis                                                       | Dibuat dari target untuk stratifikasi lipatan dan perhitungan metrik; tidak masuk matriks fitur sehingga tidak membocorkan target                                                                                             |

Tidak ada fitur turunan baru yang dipakai sebagai prediktor. Seleksi fitur statistik (misalnya uji univariat) sengaja tidak dilakukan karena seleksi pada data yang sama dengan evaluasi berisiko menimbulkan optimisme pada sampel sekecil ini, sedangkan *Random Forest* sudah menurunkan bobot variabel yang tidak informatif. Pengaruh membuang school dan atribut proksi sosial diperiksa secara terpisah melalui uji ablasi pada Subbab 5.3.2. Skenario utama memakai 29 fitur, skenario pertengahan periode 30 fitur.

## 3.4 Strategi *Split* dan Pencegahan *Data Leakage*

Data tidak memuat identitas siswa berulang maupun urutan waktu (Subbab 2.6), sehingga pembagian acak sudah sesuai dan tidak diperlukan pembagian berkelompok atau berdasarkan waktu. Dua prosedur dipakai dan hasilnya dilaporkan terpisah sesuai uraian pada Lampiran A.4.

Prosedur pertama, yang menjadi dasar evaluasi utama, adalah validasi silang berulang berstrata (RepeatedStratifiedKFold) dengan 5 lipatan dan 3 pengulangan, *seed* 42, sehingga terdapat 15 pasangan data latih dan data uji (sekitar 316 latih dan 79 uji). Strata dibentuk dari kombinasi G3 \< 10 dan g3_zero, yaitu tiga lapisan: 265 siswa dengan G3 ≥ 10, 92 siswa dengan 0 \< G3 \< 10, dan 38 siswa dengan G3 = 0. Dengan demikian setiap lipatan uji memuat sekitar delapan siswa dengan G3 = 0. Prosedur kedua adalah pembagian acak 80:20 (random_state = 42; 316 latih dan 79 uji) pada Notebook 02, dipakai untuk penalaan hiperparameter, pemilihan model, dan *permutation importance*.

**Tabel 3.4** Risiko kebocoran data dan langkah pencegahannya

| **Risiko**                                        | **Langkah pencegahan**                                                                                                                                                                                     |
|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Kebocoran waktu dari prediktor                    | G1 dan G2 dikeluarkan; absences dikeluarkan pada skenario utama                                                                                                                                            |
| Kebocoran dari transformasi                       | *Imputer*, *scaler*, dan *encoder* dipasang di dalam *Pipeline* sehingga hanya dipelajari dari data latih tiap lipatan (make_preprocessor(X.iloc\[tr\])) lalu diterapkan ke data uji dengan transform saja |
| Kebocoran dari pemilihan model dan hiperparameter | Pada Notebook 02, GridSearchCV dan pemilihan model memakai validasi silang pada 316 data latih; 79 data uji dipakai satu kali untuk evaluasi akhir                                                         |
| Kebocoran target lewat label turunan              | risk dan g3_zero hanya dipakai membagi lipatan dan menghitung metrik, tidak menjadi fitur                                                                                                                  |
| Ambang peringatan yang dicari dari hasil          | Ambang prediksi 11 ditetapkan pada config.yaml sebelum evaluasi; ambang 10 dan 10,5 hanya ditampilkan sebagai analisis sensitivitas                                                                        |
| Data yang berbeda dari dokumentasi                | *Checksum* SHA-256 dan dimensi data diperiksa sebelum pelatihan (src/common.py)                                                                                                                            |

Masih ada celah yang tidak dapat ditutup oleh prosedur di atas: pemilihan skenario, model, dan ambang dilakukan pada data yang sama dengan evaluasi (walau melalui validasi silang), dan tidak tersedia data uji eksternal. Kinerja yang dilaporkan karena itu perlu dibaca sebagai perkiraan yang cenderung optimistis (Subbab 6.2).

# BAB IV: *MODELING*

## 4.1 *Baseline*

*Baseline* adalah DummyRegressor dengan strategi rata-rata, yaitu memprediksi rata-rata G3 data latih (sekitar 10,42) untuk setiap siswa. Pada skenario utama dengan validasi silang berulang, *baseline* menghasilkan RMSE 4,578 (simpangan baku antar-lipatan 0,203), MAE 3,433, dan R² −0,008. R² sedikit negatif wajar karena rata-rata data latih tidak persis sama dengan rata-rata data uji. Pada pembagian 80:20 Notebook 02, *baseline* menghasilkan MAE 3,646, RMSE 4,550, dan R² −0,010.

Untuk penapisan risiko, *baseline* menandai seluruh siswa sebagai berisiko karena prediksi 10,42 berada di bawah ambang 11. Akibatnya *recall* sama dengan 1,000 dan *precision* sama dengan 0,329, yaitu proporsi siswa berisiko pada data (130 dari 395). *Recall* sempurna ini tidak bermakna karena beban peringatannya 395 siswa. Pembanding yang adil bagi model adalah *precision* 0,329 dan beban peringatan tersebut: model baru berguna bila menghasilkan *precision* di atas 0,329 sambil menjaga *recall* minimal 0,70.

## 4.2 Kandidat Model

Dua kandidat dibandingkan dengan *baseline*, masing-masing mewakili satu keluarga model. Kedua kandidat dipilih berdasarkan karakteristik data (395 baris, campuran variabel kategorikal dan ordinal, hubungan dengan target yang diperkirakan lemah), bukan berdasarkan hasil evaluasi.

*Ridge Regression* adalah regresi linear dengan penalti L2 (alpha = 1,0). Penalti menstabilkan koefisien pada 55 kolom yang saling berkorelasi hasil *one-hot* dengan hanya sekitar 316 baris latih per lipatan. Model ini mudah ditafsirkan dan berfungsi sebagai pembanding linear. Notebook 02 memakai *Linear Regression* tanpa regularisasi untuk fungsi pembanding yang sama.

*Random Forest Regressor* (Breiman, 2001) merata-ratakan prediksi 300 pohon keputusan yang dilatih dari sampel *bootstrap*. Model ini dapat menangkap hubungan nonlinear dan interaksi antar-atribut tanpa asumsi bentuk fungsi, tidak memerlukan penskalaan, tidak peka terhadap nilai ekstrem, dan menyediakan ukuran kepentingan fitur. Konfigurasi pada skrip (config.yaml) adalah n_estimators = 300, min_samples_leaf = 1, dan max_features = 1,0 (setiap simpul mempertimbangkan semua fitur sehingga setara dengan *bagging* pohon); Notebook 02 memakai min_samples_leaf = 2. *Seed* acak di semua tempat adalah 42.

Model lain, misalnya *gradient boosting* atau klasifikasi langsung untuk G3 \< 10, tidak dicoba karena sampel kecil membuat penalaan banyak model berisiko menyesuaikan diri terhadap data yang sama; kandidat tersebut dicatat sebagai saran pada Subbab 6.3.

## 4.3 Validasi dan *Hyperparameter Tuning*

Validasi pada jalur skrip memakai 15 lipatan berstrata seperti dijelaskan pada Subbab 3.4. Pada jalur notebook, pemilihan model memakai KFold 5 lipatan teracak (*seed* 42) pada 316 data latih. Penalaan *Random Forest* dilakukan pada Notebook 02 dengan GridSearchCV atas 16 kombinasi max_depth (3, 5, 10, tanpa batas) dan min_samples_leaf (1, 2, 5, 10), dengan 300 pohon dan skenario yang memakai absences. Hasilnya ditampilkan pada Gambar 4.1, dan parameter yang dicoba dirangkum pada Tabel 4.1.

![Gambar 4.1 RMSE validasi silang untuk 16 kombinasi hiperparameter Random Forest; kotak menandai konfigurasi yang dipakai pada Notebook 02](gambar/image8.png)

**Gambar 4.1** RMSE validasi silang untuk 16 kombinasi hiperparameter *Random Forest*; kotak menandai konfigurasi yang dipakai pada Notebook 02

**Tabel 4.1** *Hyperparameter* yang dicoba dan nilai terbaik

| **Model**                         | ***Hyperparameter* yang dicoba**                                                                | **Nilai terbaik**                                                                                                      |
|-----------------------------------|-------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| *Random Forest* (Notebook 02)     | max_depth ∈ {3, 5, 10, tanpa batas}; min_samples_leaf ∈ {1, 2, 5, 10}; n_estimators = 300 tetap | max_depth = 10 dan min_samples_leaf = 1 (CV RMSE 3,918). Konfigurasi yang dipakai (tanpa batas dan 2) memperoleh 3,930 |
| *Random Forest* (skrip)           | Tidak dituning ulang                                                                            | n_estimators = 300, min_samples_leaf = 1, max_features = 1,0 (config.yaml)                                             |
| *Ridge Regression* (skrip)        | Tidak dituning                                                                                  | alpha = 1,0 (ditetapkan di config.yaml)                                                                                |
| *Linear Regression* (Notebook 02) | Tidak memiliki hiperparameter                                                                   | –                                                                                                                      |

Seluruh 16 kombinasi berada pada rentang CV RMSE 3,918 sampai 3,964, atau selisih 0,046 poin, jauh lebih kecil daripada simpangan baku antar-lipatan (0,29 pada Notebook 02). Hiperparameter yang diuji karena itu nyaris tidak memengaruhi kinerja, dan selisih 0,012 antara konfigurasi terbaik dan konfigurasi yang dipakai tidak cukup untuk mengganti konfigurasi. *Ridge* tidak dituning sehingga perbandingan dengan *Random Forest* tidak sepenuhnya seimbang dari sisi upaya penalaan.

Pengendalian *overfitting* dilakukan melalui rata-rata 300 pohon, pengujian max_depth dan min_samples_leaf, serta pelaporan simpangan baku antar-lipatan. Meski begitu, *Random Forest* tetap menghafal data latih: rata-rata RMSE pada data latih adalah 1,595, sedangkan pada data uji lipatan 4,294, selisih sekitar 2,7 poin. Selisih ini menandakan *overfitting* yang tidak dapat dihilangkan oleh hiperparameter yang diuji; estimasi kinerja tetap jujur karena selalu dihitung pada data uji lipatan, bukan pada data latih.

# BAB V: *EVALUATION*

## 5.1 Hasil Metrik dan Perbandingan Model

### 5.1.1 Perbandingan Kinerja Model

Evaluasi utama memakai skenario prediksi awal tahun: 395 siswa, tanpa G1, G2, dan absences, dengan validasi silang berulang berstrata (15 lipatan). Metrik dirata-ratakan per lipatan; siswa dianggap berisiko bila G3 \< 10 dan diberi peringatan bila prediksi G3 \< 11. Hasilnya ada pada Tabel 5.1 dan Gambar 5.1.

**Tabel 5.1** Perbandingan kinerja model pada skenario utama (rata-rata 15 lipatan)

| **Model**            | **RMSE (SD)** | **MAE** | **R²** | ***Recall*** | ***Precision*** |
|----------------------|---------------|---------|--------|--------------|-----------------|
| *Baseline* rata-rata | 4,578 (0,203) | 3,433   | −0,008 | 1,000        | 0,329           |
| *Ridge Regression*   | 4,377 (0,354) | 3,336   | 0,078  | 0,715        | 0,421           |
| *Random Forest*      | 4,294 (0,377) | 3,243   | 0,112  | 0,744        | 0,427           |

![Gambar 5.1 Perbandingan RMSE (dengan simpangan baku antar-lipatan) dan R² pada skenario utama; garis putus-putus menandai target pada Bab I](gambar/image10.png)

**Gambar 5.1** Perbandingan RMSE (dengan simpangan baku antar-lipatan) dan R² pada skenario utama; garis putus-putus menandai target pada Bab I

*Random Forest* menjadi model terbaik pada semua metrik, tetapi marginnya kecil. RMSE turun 0,284 poin (6,2%) dari *baseline*, dan *Random Forest* lebih baik daripada *baseline* pada 14 dari 15 lipatan. Keunggulan atas *Ridge* hanya 0,082 poin RMSE dan hanya terlihat pada 9 dari 15 lipatan; selisih tersebut lebih kecil daripada simpangan baku antar-lipatan (0,35–0,38), sehingga keunggulan *Random Forest* atas *Ridge* tidak dapat dinyatakan pasti. Gambar 5.2 menunjukkan bahwa prediksi *Random Forest* berkumpul pada rentang sempit (sekitar 8–12) sehingga korelasinya dengan nilai aktual hanya 0,37.

![Gambar 5.2 Nilai aktual terhadap prediksi luar-lipatan Random Forest (kiri) dan residualnya (kanan); titik merah adalah siswa dengan G3 = 0](gambar/image2.png)

**Gambar 5.2** Nilai aktual terhadap prediksi luar-lipatan *Random Forest* (kiri) dan residualnya (kanan); titik merah adalah siswa dengan G3 = 0

Notebook 02 memberi perbandingan tambahan pada pembagian 80:20 dengan absences sebagai fitur (Tabel 5.2). *Random Forest* dipilih karena CV RMSE terendah (3,930) dan pada 79 data uji menghasilkan MAE 3,041, RMSE 3,804, dan R² 0,294. Hasil *Linear Regression* menunjukkan bahaya satu pembagian kecil: model itu lebih baik daripada *baseline* pada 79 data uji (R² 0,141) tetapi lebih buruk daripada *baseline* pada validasi silang (R² −0,092). R² uji *Random Forest* (0,294) juga lebih tinggi daripada R² validasi silangnya (0,209) pada data yang sama. Kedua gejala ini mendukung keputusan memakai validasi silang berulang sebagai evaluasi utama.

**Tabel 5.2** Hasil Notebook 02: pembagian 80:20 (n uji = 79) dan validasi silang 5 lipatan pada data latih, dengan absences

| **Model**              | **MAE uji** | **RMSE uji** | **R² uji** | **CV RMSE** | **CV R²** |
|------------------------|-------------|--------------|------------|-------------|-----------|
| *Baseline* (rata-rata) | 3,646       | 4,550        | −0,010     | 4,563       | −0,035    |
| *Linear Regression*    | 3,395       | 4,196        | 0,141      | 4,607       | −0,092    |
| *Random Forest*        | 3,041       | 3,804        | 0,294      | 3,930       | 0,209     |

### 5.1.2 Skenario Penggunaan dan Analisis Sensitivitas

Tabel 5.3 membandingkan *Random Forest* pada tiga skenario. Skenario B memakai absences dan mewakili kondisi pertengahan periode, sedangkan skenario C mengeluarkan 38 siswa dengan G3 = 0 dari evaluasi maupun pelatihan. Angka pada Tabel 2.5 berasal dari pemeriksaan sensitivitas awal dan berbeda tipis dari angka formal ini (selisih RMSE tidak lebih dari 0,06); angka pada bab inilah yang menjadi rujukan.

**Tabel 5.3** Kinerja *Random Forest* pada tiga skenario (rata-rata 15 lipatan)

| **Skenario**                            | **n** | **RMSE (*baseline*)** | **MAE** | **R²** | ***Recall*** | **Prec.** | **SD RMSE** |
|-----------------------------------------|-------|-----------------------|---------|--------|--------------|-----------|-------------|
| A. Awal tahun, tanpa absences (utama)   | 395   | 4,294 (4,578)         | 3,243   | 0,112  | 0,744        | 0,427     | 0,377       |
| B. Pertengahan periode, dengan absences | 395   | 3,848 (4,578)         | 2,910   | 0,285  | 0,746        | 0,455     | 0,414       |
| C. Awal tahun, tanpa siswa G3 = 0       | 357   | 2,917 (3,226)         | 2,342   | 0,169  | 0,576        | 0,396     | 0,259       |

Skenario B jauh lebih baik, tetapi absences tidak tersedia pada awal tahun, dan sumbangannya bukan berasal dari hubungan substantif dengan capaian belajar. Pada *Ridge*, absences hampir tidak membantu (RMSE 4,362 dan R² 0,084 dengan absences), sedangkan model pohon memanfaatkannya; pola ini sejalan dengan temuan pada Subbab 2.3.1 bahwa absences terutama mengenali pola pencatatan siswa G3 = 0. Skenario C memperlihatkan bahwa sebagian kinerja pada seluruh data berasal dari kelompok G3 = 0: setelah dikeluarkan, RMSE hanya turun 9,6% dari *baseline* (2,917 terhadap 3,226) dan *recall* turun menjadi 0,576.

### 5.1.3 Faktor yang Paling Berpengaruh

Kepentingan fitur dihitung dengan *permutation importance* pada skenario utama: pada setiap dari 15 lipatan, model dilatih pada data latih, lalu setiap fitur diacak lima kali pada data uji dan kenaikan MAE dicatat. Karena Bab I tidak mendefinisikan kata konsisten, laporan ini mendefinisikannya sebagai kenaikan MAE yang positif pada sedikitnya 12 dari 15 lipatan. Gambar 5.3 menampilkan sepuluh fitur teratas.

![Gambar 5.3 Permutation importance Random Forest pada skenario utama (rata-rata 15 lipatan; batang galat adalah satu simpangan baku; angka di kanan adalah jumlah lipatan dengan nilai positif)](gambar/image12.png)

**Gambar 5.3** *Permutation importance* *Random Forest* pada skenario utama (rata-rata 15 lipatan; batang galat adalah satu simpangan baku; angka di kanan adalah jumlah lipatan dengan nilai positif)

Atribut failures sangat dominan: mengacak failures menaikkan MAE rata-rata 0,41 poin, positif pada 15 dari 15 lipatan dan selalu masuk lima teratas. Fitur kedua, schoolsup, hanya 0,085 poin, atau sekitar seperlima dari failures. Tujuh atribut memenuhi definisi konsisten di atas: failures, studytime, schoolsup, freetime, guardian, goout, dan reason, sehingga target T3 (minimal lima atribut) terpenuhi. Dengan ukuran yang lebih ketat, yaitu masuk lima teratas pada sedikitnya 8 dari 15 lipatan, hanya empat atribut yang lolos (failures, schoolsup, guardian, dan Mjob). Selain failures, pengaruh atribut lain kecil dan simpangan bakunya sering sebanding dengan rata-ratanya.

Hasil ini tidak sepenuhnya sama dengan analisis lain pada proyek. Pada pembagian 80:20 Notebook 02 (dengan absences, 79 data uji), failures (0,477) dan absences (0,340) menempati dua urutan teratas, disusul sex (0,113), goout (0,086), dan schoolsup (0,057). Atribut sex tidak menonjol pada validasi silang (positif pada hanya 8 dari 15 lipatan), sehingga posisinya pada satu pembagian kecil tidak stabil. Ukuran berbasis impuritas pada feature_importance.csv (model yang dilatih pada seluruh 395 siswa) juga menempatkan failures di urutan pertama (0,140), diikuti Mjob, goout, Fjob, dan freetime. Ukuran impuritas cenderung menguntungkan variabel dengan banyak kategori (Strobl dkk., 2007) sehingga dipakai hanya sebagai pelengkap, sedangkan *permutation importance* dapat bias pada fitur yang saling berkorelasi (Strobl dkk., 2008). Seluruh angka kepentingan menunjukkan ketergantungan model, bukan pengaruh sebab-akibat; failures tinggi tidak membuktikan bahwa kegagalan sebelumnya menyebabkan nilai rendah.

## 5.2 Interpretasi Hasil dalam Konteks *Stakeholder*

Tabel 5.4 membandingkan hasil dengan target pada Subbab 1.4. Target tidak diubah setelah hasil diketahui, sesuai komitmen pada Subbab 1.4 dan catatan terbuka pada Subbab 2.6. Angka RMSE sekitar 3,80 dan R² sekitar 0,30 yang menjadi dasar target pada Bab I ternyata berasal dari model dengan absences (skenario B), bukan skenario awal tahun yang dipilih sebagai skenario utama.

**Tabel 5.4** Capaian terhadap target pada Bab I

| **Ukuran**                                           | **Target**                    | **Skenario utama (A)**                  | **Skenario pertengahan periode (B)** | **Status skenario utama**          |
|------------------------------------------------------|-------------------------------|-----------------------------------------|--------------------------------------|------------------------------------|
| RMSE                                                 | ≤ 4,00                        | 4,294                                   | 3,848                                | Tidak tercapai                     |
| MAE                                                  | ≤ 3,20                        | 3,243                                   | 2,910                                | Tidak tercapai (selisih 0,04)      |
| R²                                                   | ≥ 0,20                        | 0,112                                   | 0,285                                | Tidak tercapai                     |
| *Recall* G3 \< 10 (ambang prediksi 11)               | ≥ 0,70                        | 0,744                                   | 0,746                                | Tercapai                           |
| *Precision*                                          | Dilaporkan (indikatif ≥ 0,40) | 0,427                                   | 0,455                                | Tercapai                           |
| Rasio RMSE terbesar terhadap terkecil antar-kelompok | ≤ 1,25                        | 1,01–1,13 (batas atas selang 1,23–1,33) | Tidak dihitung                       | Nilai titik tercapai; selang lebar |
| Simpangan baku RMSE antar-lipatan                    | Dilaporkan                    | 0,377                                   | 0,414                                | Dilaporkan                         |

Dalam bahasa yang dipakai guru dan wali kelas, hasil skenario utama berarti sebagai berikut. Prediksi meleset rata-rata sekitar 3,2 poin pada skala 0–20 (MAE), sehingga prediksi 11 tidak dapat dibedakan tegas dari nilai sebenarnya 8 atau 14. Atribut yang tersedia hanya menjelaskan sekitar 11% variasi nilai akhir antar-siswa (R² = 0,112). Pada ambang peringatan 11, sekitar 74 dari setiap 100 siswa berisiko berhasil ditandai dan 26 terlewat, sedangkan dari setiap 100 peringatan hanya sekitar 43 yang benar (Gambar 5.4). Dari 395 siswa, rata-rata sekitar 226 (57%) menerima peringatan: 97 benar dan 130 keliru, dengan 33 siswa berisiko tidak terdeteksi. *Precision* 0,427 hanya sekitar 1,3 kali *precision* *baseline* (0,329), sehingga model berfungsi sebagai penapis kasar, bukan penentu keputusan.

![Gambar 5.4 Matriks kebingungan pada ambang peringatan prediksi G3 < 11 (rata-rata per ulangan, skenario utama)](gambar/image5.png)

**Gambar 5.4** Matriks kebingungan pada ambang peringatan prediksi G3 \< 11 (rata-rata per ulangan, skenario utama)

Terhadap target, T2 (penapisan) tercapai, sedangkan T1 (akurasi regresi) tidak tercapai pada skenario utama dan hanya tercapai pada skenario B yang bergantung pada absences. Kesimpulan ini tidak diperhalus: pada pertanyaan seberapa baik G3 dapat diprediksi dari atribut yang tersedia di awal tahun, jawaban data adalah hanya sedikit lebih baik daripada menebak rata-rata.

## 5.3 Analisis Error, *Fairness*, dan *Robustness*

### 5.3.1 Pada Kasus Apa Model Salah

**Tabel 5.5** Galat prediksi luar-lipatan menurut kelompok nilai G3 (*Random Forest*, skenario utama)

| **Kelompok** | **n** | **Rata-rata aktual** | **Rata-rata prediksi** | **Bias (prediksi − aktual)** | **MAE** | **RMSE** |
|--------------|-------|----------------------|------------------------|------------------------------|---------|----------|
| G3 = 0       | 38    | 0,0                  | 9,1                    | +9,1                         | 9,09    | 9,44     |
| 1 ≤ G3 ≤ 9   | 92    | 7,6                  | 9,3                    | +1,7                         | 2,62    | 3,16     |
| 10 ≤ G3 ≤ 14 | 192   | 11,6                 | 10,4                   | −1,2                         | 1,89    | 2,50     |
| 15 ≤ G3 ≤ 20 | 73    | 16,2                 | 11,7                   | −4,5                         | 4,54    | 5,02     |

Prediksi luar-lipatan dirata-ratakan atas tiga ulangan. RMSE gabungan seluruh siswa adalah 4,31, sedikit berbeda dari rata-rata per lipatan (4,29) karena cara agregasi.

![Gambar 5.5 Rata-rata nilai G3 aktual dan prediksi menurut kelompok nilai](gambar/image9.png)

**Gambar 5.5** Rata-rata nilai G3 aktual dan prediksi menurut kelompok nilai

Dua pola galat terlihat jelas pada Tabel 5.5 dan Gambar 5.5. Pertama, 38 siswa dengan G3 = 0 (9,6% siswa) menyumbang sekitar 46% dari seluruh jumlah kuadrat galat; model memprediksi mereka rata-rata 9,1 karena atribut yang tersedia hampir tidak membedakan mereka dari siswa lain. Bila kelompok ini dikeluarkan dari penilaian (model tetap dilatih pada semua siswa), RMSE gabungan turun dari 4,31 menjadi 3,33. Ini lebih mencerminkan sifat data (G3 = 0 diduga menandai ketidakikutsertaan dalam penilaian) daripada kelemahan algoritma. Kedua, prediksi menyempit ke arah rata-rata: siswa bernilai tinggi (15–20) diprediksi terlalu rendah rata-rata 4,5 poin, sedangkan siswa bernilai rendah diprediksi terlalu tinggi. Karena prediksi menumpuk di sekitar 8–12, banyak siswa yang jatuh dekat ambang 11, yang menjelaskan tingginya peringatan keliru. Model tidak cocok untuk membedakan siswa berprestasi tinggi.

### 5.3.2 Keadilan antar Kelompok dan Uji Ablasi

Audit dilakukan sesuai rencana pada Subbab 1.6 dan 2.5 untuk jenis kelamin, sekolah, dan tipe alamat; kelompok dengan n kurang dari 30 (misalnya siswa berusia 19 tahun ke atas, 29 siswa) tidak diaudit. Selang kepercayaan 95% diperoleh dari *bootstrap* 2.000 kali atas siswa.

**Tabel 5.6** Kinerja *Random Forest* menurut kelompok (skenario utama)

| **Atribut**   | **Kelompok**  | **n** | **Berisiko** | **RMSE (selang 95%)** | ***Recall*** | ***Precision*** |
|---------------|---------------|-------|--------------|-----------------------|--------------|-----------------|
| Jenis kelamin | Perempuan     | 208   | 75           | 4,54 (4,05–5,03)      | 0,778        | 0,413           |
|               | Laki-laki     | 187   | 55           | 4,04 (3,53–4,53)      | 0,697        | 0,454           |
| Sekolah       | GP            | 349   | 113          | 4,34 (3,96–4,72)      | 0,723        | 0,430           |
|               | MS            | 46    | 17           | 4,08 (3,26–4,75)      | 0,882        | 0,413           |
| Tipe alamat   | Perkotaan (U) | 307   | 97           | 4,30 (3,89–4,73)      | 0,732        | 0,438           |
|               | Perdesaan (R) | 88    | 33           | 4,35 (3,68–4,97)      | 0,778        | 0,401           |

Rasio RMSE terbesar terhadap terkecil adalah 1,13 untuk jenis kelamin, 1,06 untuk sekolah, dan 1,01 untuk tipe alamat, semuanya di bawah target 1,25. Namun batas atas selang kepercayaan 95% untuk rasio tersebut mencapai 1,33 (jenis kelamin), 1,33 (sekolah), dan 1,23 (alamat); jadi dengan ukuran sampel ini tidak dapat dipastikan bahwa target keadilan terpenuhi untuk jenis kelamin dan sekolah. Kelompok MS hanya 46 siswa dengan 17 siswa berisiko, sehingga selangnya lebar dan *recall* 0,882 bergeser sekitar 5,9 poin persentase hanya karena satu siswa. Dalam hal kesempatan terdeteksi, *recall* laki-laki (0,697) lebih rendah sekitar 8 poin persentase daripada perempuan (0,778) dan berada di bawah target 0,70; perbedaan ini tidak diuji signifikansinya, tetapi menunjukkan bahwa siswa laki-laki berisiko lebih sering terlewat.

Uji ablasi yang dijanjikan pada Subbab 1.6 dan 2.5 dilakukan dengan mengeluarkan school dan tujuh atribut proksi sosial (sex, age, address, Medu, Fedu, Mjob, Fjob) dari skenario utama (Tabel 5.7).

**Tabel 5.7** Hasil uji ablasi atribut sensitif (*Random Forest*, skenario utama)

| **Himpunan fitur**             | **Jumlah fitur** | **RMSE** | **R²** | ***Recall*** | **Prec.** |
|--------------------------------|------------------|----------|--------|--------------|-----------|
| Semua fitur                    | 29               | 4,294    | 0,112  | 0,744        | 0,427     |
| Tanpa school                   | 28               | 4,285    | 0,116  | 0,749        | 0,430     |
| Tanpa proksi sosial            | 22               | 4,319    | 0,102  | 0,723        | 0,426     |
| Tanpa school dan proksi sosial | 21               | 4,320    | 0,102  | 0,721        | 0,417     |

Mengeluarkan school tidak menurunkan kinerja sama sekali, dan mengeluarkan tujuh proksi sosial menaikkan RMSE hanya 0,025 poin (simpangan baku antar-lipatan 0,33–0,38) serta menurunkan *recall* sekitar dua poin persentase. Kinerja model karenanya tidak bergantung pada atribut tersebut, dan atribut itu dapat dikeluarkan dengan biaya prediksi yang sangat kecil; langkah ini direkomendasikan bila model dipakai. Ablasi tidak menjamin hilangnya bias, sebab atribut lain (misalnya guardian dan schoolsup) masih dapat berkorelasi dengan status sosial.

### 5.3.3 *Robustness*

Stabilitas. RMSE antar-lipatan berkisar dari 3,69 sampai 4,74 (simpangan baku 0,377), sedangkan rata-rata per ulangan hampir sama (4,32; 4,30; 4,26). Estimasi tunggal dari satu pembagian dengan 79 data uji karenanya dapat meleset jauh, seperti terlihat pada *Linear Regression* (Tabel 5.2). Ketergantungan pada G3 = 0. *Recall* 0,744 tercapai bila siswa G3 = 0 ikut dilatih; bila kelompok ini dikeluarkan hanya dari data latih (data uji sama), *recall* turun menjadi 0,577. Dari rata-rata 96,7 siswa yang terdeteksi, 28 adalah siswa G3 = 0. Target *recall* 0,70 karena itu bergantung pada kemampuan model mengenali profil siswa yang diduga tidak mengikuti penilaian, bukan semata capaian belajar. Ambang. Sensitivitas terhadap ambang dibahas pada Subbab 5.4. Ukuran sampel. Hasil per kelompok kecil (MS, 17 siswa berisiko) bersifat indikatif.

## 5.4 *Cost–Benefit*

Data tidak memuat biaya intervensi sehingga analisis ini tidak dinyatakan dalam satuan uang, melainkan dalam jumlah siswa per 395 siswa. Tabel 5.8 membandingkan tiga ambang peringatan (rata-rata tiga ulangan, model dilatih pada semua siswa) dengan strategi tanpa model yang menandai semua siswa.

**Tabel 5.8** Beban peringatan dan hasil deteksi pada beberapa ambang (per 395 siswa)

| **Strategi**                    | **Peringatan** | **Terdeteksi** | **Terlewat** | **Peringatan keliru** | ***Recall*** | **Prec.** |
|---------------------------------|----------------|----------------|--------------|-----------------------|--------------|-----------|
| Tanpa model (semua ditandai)    | 395,0          | 130,0          | 0,0          | 265,0                 | 1,000        | 0,329     |
| Ambang prediksi \< 10           | 151,3          | 73,7           | 56,3         | 77,7                  | 0,567        | 0,487     |
| Ambang prediksi \< 10,5         | 186,7          | 85,7           | 44,3         | 101,0                 | 0,659        | 0,459     |
| Ambang prediksi \< 11 (dipakai) | 226,3          | 96,7           | 33,3         | 129,7                 | 0,744        | 0,427     |

Manfaat. Pada ambang 11, sekitar 97 dari 130 siswa berisiko (74%) terjaring di awal tahun tanpa G1 dan G2, sehingga bimbingan dapat dimulai sebelum nilai periode pertama keluar. Beban pemeriksaan turun sekitar 43% dibandingkan memeriksa semua siswa (226 terhadap 395 siswa). Biaya. Guru harus meninjau sekitar 57% siswa, 130 di antaranya peringatan keliru yang berisiko menimbulkan stigma (Subbab 1.6); selain itu 33 siswa berisiko (sekitar 26%) tetap tidak terdeteksi dan mungkin kurang diperhatikan karena sudah ada alat penapis.

Analisis marginal menunjukkan batas efisiensinya. Menaikkan ambang dari 10 ke 11 menambah sekitar 75 peringatan, tetapi hanya 23 di antaranya benar (31%), lebih rendah daripada proporsi siswa berisiko (32,9%) yang akan dicapai oleh penandaan acak; sisanya, sekitar 52 peringatan, keliru. Dari 10 ke 10,5, 34% tambahan peringatan benar, dan dari 10,5 ke 11 hanya 28%. Dengan kata lain, *recall* tambahan dibeli dengan efisiensi yang hampir sama dengan menebak. Ambang 11 hanya layak bila satu siswa berisiko yang terlewat dinilai lebih merugikan daripada sekitar 2,3 peringatan keliru (52 per 23 tambahan terdeteksi). Ambang 10 membuat beban lebih ringan (151 peringatan) tetapi *recall* 0,567 berada di bawah target.

Keputusan yang diambil: ambang 11 dipertahankan karena ditetapkan sebelum evaluasi dan memenuhi target *recall* pada Bab I, tetapi model diposisikan sebagai penapis kasar yang dipakai bersama pertimbangan guru. Pemilihan ambang akhir sebaiknya mengikuti kapasitas bimbingan sekolah dan diuji melalui pilot pada data lokal sebelum dipakai secara operasional.

# BAB VI: KESIMPULAN DAN SARAN

## 6.1 Kesimpulan

Proyek ini membangun dan mengevaluasi model regresi untuk memprediksi nilai akhir Matematika (G3) siswa tanpa G1 dan G2, memakai *dataset* Student Performance (395 siswa) dengan alur CRISP-DM. Jawaban atas tiga pertanyaan penelitian pada Subbab 1.1.1 adalah sebagai berikut.

Pertama, kemampuan prediksi G3 tanpa G1 dan G2 terbatas. Pada skenario awal tahun, *Random Forest* mencapai RMSE 4,294 dan R² 0,112 (*baseline* 4,578 dan −0,008), perbaikan RMSE sebesar 6,2% yang unggul atas *baseline* pada 14 dari 15 lipatan, tetapi tidak jelas lebih baik daripada *Ridge*. Target T1 (RMSE ≤ 4,00 dan R² ≥ 0,20) tidak tercapai pada skenario ini; target tersebut baru tercapai pada skenario pertengahan periode dengan absences (RMSE 3,848; R² 0,285), yang tidak sesuai untuk deteksi dini dan kontribusinya terutama berasal dari pengenalan pola G3 = 0.

Kedua, atribut yang paling berpengaruh adalah failures, dengan efek hampir lima kali atribut kedua (schoolsup). Tujuh atribut konsisten pada validasi silang berulang sehingga T3 terpenuhi menurut definisi operasional laporan ini, tetapi hanya failures yang pengaruhnya besar. Seluruh temuan ini bersifat asosiatif dan bukan sebab-akibat.

Ketiga, prediksi dapat dipakai sebagai penapis kasar siswa berisiko. Pada ambang prediksi 11, *recall* 0,744 dan *precision* 0,427 memenuhi T2, tetapi dengan beban sekitar 226 peringatan per 395 siswa (130 keliru) dan 33 siswa berisiko yang terlewat. *Recall* bergantung pada pelatihan dengan siswa G3 = 0 (turun menjadi 0,577 bila dikeluarkan), *recall* laki-laki (0,697) lebih rendah daripada perempuan (0,778), dan kinerja model tidak bergantung pada school maupun atribut proksi sosial berdasarkan uji ablasi.

**Tabel 6.1** Ringkasan pencapaian tujuan proyek

| **Tujuan**                   | **Target**                                                      | **Hasil pada skenario utama**                                 | **Status**     |
|------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------|----------------|
| T1. Model prediksi G3        | RMSE ≤ 4,00 dan R² ≥ 0,20; lebih baik dari *baseline*           | RMSE 4,294; R² 0,112; lebih baik dari *baseline*              | Tidak tercapai |
| T2. Penapisan siswa berisiko | *Recall* ≥ 0,70 pada ambang prediksi 11; *precision* dilaporkan | *Recall* 0,744; *precision* 0,427                             | Tercapai       |
| T3. Faktor berpengaruh       | Minimal 5 atribut konsisten pada validasi silang berulang       | 7 atribut positif pada ≥ 12 dari 15 lipatan; failures dominan | Tercapai       |

Keputusan akhir proyek: *Random Forest* dipilih sebagai model karena kinerja terbaik pada kedua jalur evaluasi; absences tidak dipakai untuk prediksi awal tahun; dan model hanya layak dipakai sebagai alat bantu yang hasilnya selalu ditinjau manusia, bukan sebagai penaksir nilai maupun penentu perlakuan terhadap siswa.

## 6.2 Keterbatasan

Data. Sampel hanya 395 siswa dari dua sekolah di Portugal sekitar tahun ajaran 2005–2006 dengan 88,4% dari satu sekolah, sehingga generalisasi ke sekolah lain, apalagi ke konteks Indonesia, tidak dijamin. Makna G3 = 0 tidak didokumentasikan oleh penyedia data dan hanya diduga sebagai ketidakikutsertaan dalam penilaian. Ketersediaan failures pada awal tahun merupakan asumsi yang belum diverifikasi, dan sebagian atribut (alkohol, hubungan, kesehatan) dilaporkan sendiri.

Metode. Tidak ada data uji eksternal; pemilihan skenario, model, dan ambang dilakukan pada data yang sama sehingga hasil cenderung optimistis. Notebook dan skrip adalah dua jalur dengan konfigurasi berbeda (Lampiran A.4), hiperparameter hanya dituning pada jalur notebook, dan *Ridge* tidak dituning. Hanya dua keluarga model yang dicoba. *Permutation importance* dapat bias pada fitur yang berkorelasi dan ordinal diperlakukan sebagai numerik. Audit keadilan hanya mencakup tiga atribut dengan selang yang lebar tanpa uji signifikansi, dan model final (model.joblib) dilatih pada seluruh data tanpa *hold-out*.

Hasil. R² hanya 0,112, prediksi menyempit ke arah rata-rata, dan 57% siswa menerima peringatan. Proyek tidak menguji intervensi, sehingga manfaat nyata penapisan terhadap nilai siswa tidak diketahui.

## 6.3 Saran

Untuk pengembangan lebih lanjut, pertama, konfirmasi makna G3 = 0 kepada penyedia data atau sekolah, karena kelompok ini mendominasi galat dan memengaruhi *recall*. Kedua, lakukan validasi eksternal pada data sekolah atau tahun lain. Ketiga, bandingkan model lain (*gradient boosting*, regresi logistik terregularisasi) dan klasifikasi langsung untuk G3 \< 10 dengan probabilitas terkalibrasi, sehingga ambang dapat disesuaikan dengan kapasitas bimbingan, dengan penalaan menggunakan *nested cross-validation*. Keempat, tambahkan fitur yang benar-benar tersedia di awal tahun, misalnya riwayat nilai tahun sebelumnya, atau pertimbangkan skenario setelah periode pertama bila akurasi lebih penting daripada kedinian (Cortez & Silva, 2008). Kelima, uji perbedaan *recall* antar-kelompok secara statistik dengan sampel yang lebih besar.

Untuk pemakai (guru, sekolah, dan otoritas pendidikan), daftar peringatan dipakai sebagai pemicu percakapan dan pemeriksaan manual, bukan label bagi siswa; ambang dipilih sesuai kapasitas bimbingan dengan memperhatikan Tabel 5.8; school dan atribut proksi sosial tidak dipakai; *recall* dipantau per kelompok; dan sebelum penerapan perlu pilot kecil pada data lokal yang disertai pengukuran dampak intervensi. Pemrosesan data siswa harus mengikuti prinsip minimisasi data dan perlindungan privasi (Subbab 1.6).

# DAFTAR PUSTAKA

Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324

Cortez, P. (2008). *Student Performance* \[Dataset\]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Cortez, P., & Silva, A. (2008). Using data mining to predict secondary school student performance. In A. Brito & J. Teixeira (Eds.), *Proceedings of the 5th FUture BUsiness TEChnology Conference (FUBUTEC 2008)* (pp. 5–12). EUROSIS.

Doran, G. T. (1981). There's a S.M.A.R.T. way to write management's goals and objectives. *Management Review, 70*(11), 35–36.

European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 on the protection of natural persons with regard to the processing of personal data (General Data Protection Regulation). *Official Journal of the European Union*, L 119, 1–88. https://eur-lex.europa.eu/eli/reg/2016/679/oj

Kizilcec, R. F., & Lee, H. (2020). *Algorithmic fairness in education*. arXiv:2007.05443. https://doi.org/10.48550/arXiv.2007.05443

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*(85), 2825–2830.

Romero, C., & Ventura, S. (2020). Educational data mining and learning analytics: An updated survey. *WIREs Data Mining and Knowledge Discovery, 10*(3), e1355.

Strobl, C., Boulesteix, A.-L., Kneib, T., Augustin, T., & Zeileis, A. (2008). Conditional variable importance for random forests. *BMC Bioinformatics, 9*, 307. https://doi.org/10.1186/1471-2105-9-307

Strobl, C., Boulesteix, A.-L., Zeileis, A., & Hothorn, T. (2007). Bias in random forest variable importance measures: Illustrations, sources and a solution. *BMC Bioinformatics, 8*, 25. https://doi.org/10.1186/1471-2105-8-25

Wirth, R., & Hipp, J. (2000). CRISP-DM: Towards a standard process model for data mining. *Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data Mining*.

# LAMPIRAN

## Lampiran A. *Repository* dan Panduan Menjalankan

Seluruh kode, notebook, data, dan keluaran proyek tersedia pada repositori GitHub kelompok di https://github.com/chtrn/48_IF-E_4-Sehat-5-Enam. Berkas README.md pada repositori menjelaskan struktur dan cara menjalankannya; subbab berikut merinci komponen, konfigurasi, dan prosedur menjalankan ulang.

### A.1 Struktur Portofolio

Komponen portofolio disusun agar sumber data, proses eksplorasi, pemodelan, dan artefak hasil dapat ditelusuri secara terpisah tetapi tetap berada dalam satu alur proyek.

```text
48_IF-E_4-Sehat-5-Enam/
├── README.md
├── requirements.txt
├── config.yaml
├── data/
│   ├── raw/
│   │   └── student-mat.csv
│   └── processed/
│       └── student-mat_cleaned.csv
├── notebooks/
│   ├── 01_business_data_understanding.ipynb
│   ├── 02_preparation_model_evaluation.ipynb
│   └── 03_clustering_profil_siswa.ipynb
├── src/
│   ├── common.py
│   ├── train.py
│   ├── merge_metrics.py
│   ├── evaluasi_dini.py
│   └── predict.py
├── laporan/
│   ├── laporan_proyek_data_science.md
│   └── gambar/
└── outputs/
    ├── metrics.json dan metrics_*.json
    ├── model.joblib
    ├── feature_importance.csv
    ├── evaluasi_dini.csv
    └── predictions_demo.csv
```

| **Komponen** | **Lokasi**                                      | **Fungsi**                                                                                                                        |
|--------------|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Data mentah  | data/raw/student-mat.csv                        | Sumber data utama berisi 395 siswa dan 33 variabel. Salinan hasil pembersihan tersedia di data/processed/student-mat_cleaned.csv. |
| Notebook 01  | notebooks/01_business_data_understanding.ipynb  | *Business Understanding*, *Data Gathering*, EDA, dan *Cleaning*.                                                                  |
| Notebook 02  | notebooks/02_preparation_model_evaluation.ipynb | *Preprocessing*, *feature selection*, pemodelan, evaluasi, dan *permutation importance*.                                          |
| Notebook 03  | notebooks/03_clustering_profil_siswa.ipynb      | Eksplorasi tambahan profil siswa menggunakan *K-Means*.                                                                           |
| Konfigurasi  | config.yaml                                     | Menyimpan *path* data, *seed*, *threshold*, validasi, parameter model, dan *output*.                                              |
| Dependensi   | requirements.txt                                | Mendokumentasikan pustaka Python untuk notebook dan skrip.                                                                        |
| Skrip        | src/                                            | Menjalankan validasi data, *training*, penggabungan metrik, evaluasi peringatan awal tahun, dan inferensi.                        |
| Keluaran     | outputs/                                        | Menyimpan model, metrik, *feature importance*, dan prediksi yang dihasilkan.                                                      |

### A.2 Notebook yang Dapat Dijalankan Ulang

Ketiga notebook menggunakan *dataset* yang sama. Notebook 01 dan Notebook 02 membentuk alur analisis utama, sedangkan Notebook 03 merupakan eksplorasi *clustering* yang dapat dijalankan secara terpisah. Notebook 01 memuat student-mat.csv melalui *path* relatif proyek dan mengunduh *dataset* UCI apabila berkas lokal belum tersedia.

| **Notebook**                          | **Tahap**                                                      | **Hasil/keluaran utama**                                                                                                                                                                                                                                             |
|---------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01_business_data_understanding.ipynb  | *Business Understanding*, *Data Gathering*, EDA, *Cleaning*    | Data 395 × 33; *missing value* 0; duplikat penuh 0; 130 siswa (32,9%) memiliki G3 \< 10; 38 siswa (9,6%) memiliki G3 = 0; 15 kandidat *outlier* pada absences.                                                                                                       |
| 02_preparation_model_evaluation.ipynb | *Preprocessing*, *Feature Selection*, *Modeling*, *Evaluation* | 30 fitur setelah G1, G2, dan G3 dikeluarkan dari X; *train* 316 dan *test* 79; model terbaik *Random Forest*; MAE 3,041; RMSE 3,804; R² 0,294. *Permutation importance* memakai 15 pengulangan dan skor neg_mean_absolute_error.                                     |
| 03_clustering_profil_siswa.ipynb      | *Clustering* eksploratif                                       | Menggunakan 9 fitur; K diuji 2–6; *silhouette* tertinggi K=2 (0,210446); klaster 0 = 275 siswa dan klaster 1 = 120 siswa. Nilai *silhouette* untuk K = 2 sampai 6 berturut-turut 0,210; 0,141; 0,129; 0,128; dan 0,120, dipadukan dengan *inertia* (metode *elbow*). |

Pada Notebook 02, target G3 dipisahkan dari prediktor, sedangkan G1 dan G2 sengaja dikeluarkan agar model tidak bergantung pada nilai periode sebelumnya. Fitur kategorikal diproses dengan imputasi modus dan *one-hot encoding*, sedangkan fitur numerik diproses dengan imputasi median dan standardisasi. Model yang dibandingkan adalah *Dummy Regressor*, *Linear Regression*, dan *Random Forest Regressor*.

Notebook 03 tidak menggunakan G3 untuk membentuk klaster. Fitur *clustering* adalah studytime, failures, absences, freetime, goout, Dalc, Walc, health, dan famrel. *Missing value* numerik diimputasi dengan median dan seluruh fitur distandardisasi menggunakan StandardScaler. Hasil *clustering* bersifat eksploratif dan tidak digunakan untuk memberi label resmi atau diagnosis kepada siswa.

### A.3 Konfigurasi Eksperimen dan Validasi Data

*Pipeline* pada folder src menggunakan config.yaml agar parameter eksperimen tercatat secara eksplisit dan dapat digunakan kembali tanpa mengubah kode sumber.

| **Parameter**                        | **Nilai**                                                        |
|--------------------------------------|------------------------------------------------------------------|
| *Dataset*                            | data/raw/student-mat.csv                                         |
| Pemisah CSV                          | ;                                                                |
| Ukuran yang diharapkan               | 395 baris × 33 kolom                                             |
| SHA-256                              | e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80 |
| Random *seed*                        | 42                                                               |
| Target                               | G3                                                               |
| Ambang risiko aktual                 | G3 \< 10                                                         |
| Ambang peringatan prediksi           | Prediksi G3 \< 11                                                |
| Fitur selalu dikeluarkan             | G1 dan G2                                                        |
| Fitur dikeluarkan pada prediksi awal | absences                                                         |
| Validasi *script*                    | 5 fold × 3 pengulangan                                           |
| *Random Forest* *script*             | 300 pohon; min_samples_leaf=1; max_features=1.0; n_jobs=1        |
| *Ridge* *script*                     | alpha=1.0                                                        |

File src/common.py membaca konfigurasi tersebut, menghitung *checksum* SHA-256, serta memeriksa jumlah baris dan kolom sebelum *training*. Pemeriksaan ini membantu memastikan eksperimen dijalankan menggunakan salinan data yang sesuai dengan data yang didokumentasikan dalam laporan.

### A.4 Hubungan Notebook dan *Pipeline* Skrip

Notebook dan skrip menggunakan *dataset* serta tujuan proyek yang sama, tetapi merupakan dua jalur eksekusi. Notebook berfungsi terutama sebagai dokumentasi analisis dan eksperimen interaktif, sedangkan folder src menyediakan *pipeline* yang lebih terstruktur untuk reprodusibilitas. Notebook 02 tidak memanggil src/train.py, dan src/train.py tidak membaca hasil Notebook 02.

```text
Jalur notebook:
data/raw/student-mat.csv
  ├──> Notebook 01 ──> Business Understanding, EDA, Cleaning
  ├──> Notebook 02 ──> Preprocessing, Modeling, Evaluation
  └──> Notebook 03 ──> K-Means Clustering

Jalur script:
data/raw/student-mat.csv + config.yaml
  └──> src/common.py ──> src/train.py
                           ├──> metrics_*.json ──> src/merge_metrics.py
                           └──> model.joblib ───> src/predict.py
```

Terdapat perbedaan konfigurasi yang perlu dicatat. Notebook 02 menggunakan *Linear Regression* sebagai model linear, menggunakan absences sebagai fitur, dan *Random Forest* dengan min_samples_leaf=2. *Pipeline* src/train.py menggunakan *Ridge Regression*; pada skenario early_all, absences dikeluarkan sesuai keputusan *Data Understanding* untuk prediksi awal tahun. Oleh karena itu, angka hasil Notebook 02 dan *pipeline* *script* tidak harus identik dan tidak ditafsirkan sebagai eksperimen yang sama.

### A.5 Lingkungan dan Dependensi

Lingkungan proyek direkomendasikan menggunakan Python 3.10–3.12. Dependensi dicatat pada requirements.txt agar instalasi pustaka dapat direproduksi.

| **Pustaka**  | **Versi**     |
|--------------|---------------|
| pandas       | \>=2.0,\<3.0  |
| numpy        | \>=1.24,\<3.0 |
| matplotlib   | \>=3.7,\<4.0  |
| seaborn      | \>=0.12,\<1.0 |
| scikit-learn | \>=1.3,\<2.0  |
| joblib       | \>=1.3,\<2.0  |
| PyYAML       | \>=6.0,\<7.0  |
| jupyterlab   | \>=4.0,\<5.0  |
| notebook     | \>=7.0,\<8.0  |

### A.6 Prosedur Menjalankan Ulang

1.  Mengambil repositori

    ```bash
    git clone https://github.com/chtrn/48_IF-E_4-Sehat-5-Enam.git
    cd 48_IF-E_4-Sehat-5-Enam
    ```

2.  Membuat virtual environment

    ```bash
    python -m venv .venv
    ```

3.  Mengaktifkan environment

    ```bash
    # Windows PowerShell
    .venv\Scripts\Activate.ps1
    # macOS/Linux
    source .venv/bin/activate
    ```

4.  Memasang dependensi

    ```bash
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    ```

5.  Menjalankan notebook

    ```bash
    jupyter lab
    ```

    Jalankan Notebook 01 → Notebook 02; Notebook 03 dapat dijalankan terpisah.

6.  Menjalankan skenario *training*

    ```bash
    python src/train.py --config config.yaml --scenario early_all
    python src/train.py --config config.yaml --scenario midperiod_all
    python src/train.py --config config.yaml --scenario early_without_g3_zero
    ```

7.  Menggabungkan metrik

    ```bash
    python src/merge_metrics.py
    ```

8.  Menjalankan inferensi

    ```bash
    python src/predict.py --model outputs/model.joblib --input data_baru.csv --sep ";"
    ```

### A.7 Artefak Keluaran

| **Artefak**                                | **Fungsi**                                                                             |
|--------------------------------------------|----------------------------------------------------------------------------------------|
| outputs/metrics_early_all.json             | Metrik skenario prediksi awal dengan seluruh observasi.                                |
| outputs/metrics_midperiod_all.json         | Metrik skenario ketika absences telah tersedia.                                        |
| outputs/metrics_early_without_g3_zero.json | Analisis sensitivitas tanpa observasi G3=0.                                            |
| outputs/metrics.json                       | Ringkasan gabungan dari tiga skenario.                                                 |
| outputs/model.joblib                       | Model yang disimpan untuk inferensi.                                                   |
| outputs/feature_importance.csv             | Ringkasan kepentingan fitur pada *pipeline* *script*.                                  |
| outputs/predictions_demo.csv               | Contoh hasil prediksi pada data baru.                                                  |
| outputs/evaluasi_dini.csv                  | Hasil evaluasi peringatan awal tahun pada kelompok uji berpasangan (sumber Tabel 5.8). |

### A.8 Rencana *Deployment*

*Deployment* dirancang secara proporsional terhadap keterbatasan *dataset* dan posisi model sebagai prototipe akademik. Model tidak langsung ditempatkan sebagai sistem keputusan otomatis.

| **Tahap**                   | **Rencana**                                                                                                                       |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 1\. Reproducibility offline | Notebook dan skrip dijalankan kembali pada data historis untuk memverifikasi *preprocessing*, *training*, serta evaluasi.         |
| 2\. Pilot data lokal        | *Pipeline* diuji pada data historis sekolah sasaran dengan memastikan fitur tersedia pada waktu prediksi.                         |
| 3\. Validasi                | Kinerja diperiksa melalui RMSE, MAE, R², *recall*, *precision*, kestabilan, dan error antar kelompok.                             |
| 4\. Batch internal          | Jika validasi lokal memadai, model digunakan periodik untuk menghasilkan daftar prioritas peninjauan.                             |
| 5\. Human-in-the-loop       | Guru atau konselor tetap menjadi pengambil keputusan akhir; prediksi hanya menjadi alat bantu.                                    |
| 6\. Monitoring              | Pantau perubahan distribusi data, penurunan performa, false warning, siswa berisiko yang terlewat, dan perubahan konteks sekolah. |

### A.9 Catatan Penggunaan dan Batasan

1.  *Dataset* hanya terdiri atas 395 siswa dari dua sekolah di Portugal sehingga validasi lokal diperlukan sebelum penggunaan pada sekolah lain.

2.  Data bersifat observasional; hubungan fitur, *feature importance*, maupun profil klaster tidak membuktikan hubungan sebab-akibat.

3.  G3=0 memiliki pola khusus dan tetap perlu dianalisis secara hati-hati ketika menafsirkan performa model.

4.  Perbedaan konfigurasi Notebook 02 dan src/train.py didokumentasikan secara terbuka; hasil keduanya tidak dianggap sebagai eksperimen identik.

5.  Hasil prediksi dan *clustering* tidak digunakan sebagai label permanen, hukuman, atau satu-satunya dasar keputusan terhadap siswa.

6.  Data mengandung atribut demografis, keluarga, kesehatan, konsumsi alkohol, dan hubungan pribadi sehingga penggunaan data harus memperhatikan privasi dan minimisasi data.

Dengan paket data, notebook, konfigurasi, requirements, dan skrip tersebut, proses proyek dapat ditelusuri dari sumber data hingga keluaran model. Namun, reprodusibilitas teknis tidak sama dengan validitas operasional; penerapan pada sekolah nyata tetap memerlukan validasi data lokal, pengawasan manusia, dan evaluasi berkala.

### A.10 Skrip Analisis Tambahan untuk Bab V

Angka pada Tabel 5.5 sampai 5.7 dan *permutation importance* lintas lipatan pada Subbab 5.1.3 dihitung ulang dari config.yaml, src/common.py, dan fungsi pada src/train.py dengan *seed* dan pembagian lipatan yang sama dengan skenario utama (hasil agregatnya identik dengan outputs/metrics_early_all.json); keluaran perhitungan tambahan ini tidak disimpan sebagai berkas terpisah di repositori. Tabel 5.8 bersumber dari outputs/evaluasi_dini.csv yang dibuat oleh src/evaluasi_dini.py dari root repositori. Grafik pada laporan disusun dari keluaran tersebut dan dari outputs/\*.json.

## Lampiran B. Kontribusi Anggota

| **No.** | **Nama (NIM)**                         | **Kontribusi**                                       |
|---------|----------------------------------------|------------------------------------------------------|
| 1       | Tazkya Syakieb Dwiningtyas (123240029) | <span class="mark">\[Isi kontribusi anggota\]</span> |
| 2       | Aisyah Yasmine Kirana (123240064)      | <span class="mark">\[Isi kontribusi anggota\]</span> |
| 3       | Chatarina Giftadiyana (123240183)      | <span class="mark">\[Isi kontribusi anggota\]</span> |
| 4       | Amalya Kumalasari (123240198)          | <span class="mark">\[Isi kontribusi anggota\]</span> |
