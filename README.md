# Movie Recommender AI (Sistem Rekomendasi Film Berbasis TF-IDF)

Proyek ini adalah sistem rekomendasi film sederhana berbasis teks (*Content-Based Filtering*) yang dibangun menggunakan Python. Program ini memanfaatkan algoritma **TF-IDF (Term Frequency - Inverse Document Frequency)** dan **Cosine Similarity** untuk menganalisis kemiripan sinopsis film, serta dilengkapi fitur **Auto-Correction (Did you mean?)** untuk menangani kesalahan pengetikan (*typo*) oleh pengguna.

Proyek ini dibuat untuk memenuhi tugas mata kuliah **Kecerdasan Buatan**.

## 🚀 Fitur Utama
* **Content-Based Recommender:** Memberikan rekomendasi film yang relevan secara otomatis berdasarkan kesamaan alur cerita/sinopsis.
* **TF-IDF Text Processing:** Mengubah teks sinopsis menjadi representasi angka (vektor) dengan mengeliminasi kata-kata umum (*stopwords bahasa Indonesia*).
* **Intelligent Query Auto-Correct:** Menggunakan algoritma *String Matching* (`difflib`) untuk mendeteksi dan mengoreksi *typo* input pengguna (Contoh: Mengetik `intarstelar` otomatis diarahkan ke `Interstellar`).
* **Interactive CLI:** Antarmuka terminal yang ramah pengguna dan interaktif.

## 🛠️ Prasyarat & Library
Pastikan Anda sudah menginstal Python dan distribusi **Anaconda** (atau Python standar) di komputer Anda. Library utama yang digunakan meliputi:
* `pandas` (Untuk manajemen data/DataFrame)
* `scikit-learn` (Untuk pemrosesan TF-IDF dan Cosine Similarity)
* `difflib` (Library bawaan Python untuk pencocokan string / anti-typo)

## 📦 Cara Instalasi & Menjalankan Program

   1. Instalasi Library Melalui Conda (Anaconda)
    Jalankan perintah berikut untuk menginstal dependensi yang diperlukan:
    conda install pandas scikit-learn

🖥️ Alur Kerja Sistem (Workflow)
Preprocessing: Program membaca dataset film dan membersihkan kata tugas yang tidak penting (stopwords seperti: di, ke, dari, yang).

Vektorisasi TF-IDF: Sinopsis film diekstrak menjadi matriks bobot kata kunci unik.

Pencarian Input & Koreksi: Sistem mengecek input user. Jika ada typo, sistem memunculkan pesan saran "Maksud Anda: '...'?" dan mengalihkan pencarian ke judul yang benar.

Perhitungan Jarak: Menggunakan Cosine Similarity untuk mengukur kedekatan sudut antar vektor film.

Output: Menampilkan 2 film teratas dengan skor kemiripan tertinggi beserta sinopsis singkatnya.