import pandas as pd
import difflib  # Library bawaan Python untuk mencocokkan teks yang mirip (anti-typo)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Dataset Film
data_film = {
    'Judul': [
        'Interstellar', 
        'The Conjuring', 
        'The Martian', 
        'Insidious', 
        'Avatar',
        'Spiderman: No Way Home',
        'The Batman',
        'The Avengers'
    ],
    'Sinopsis': [
        'Penjelajahan luar angkasa mencari planet baru untuk manusia melalui lubang cacing.',
        'Sepasang paranormal membantu keluarga yang dihantui oleh roh jahat di rumah tua.',
        'Seorang astronot bertahan hidup sendirian di planet Mars yang gersang dan terdampar.',
        'Sepasang orang tua berjuang menyelamatkan anak mereka dari roh jahat di alam gaib.',
        'Manusia menjelajahi planet fiksi luar angkasa bernama Pandora dan bertemu alien.',
        'Pahlawan super remaja manusia laba-laba berjuang menyelamatkan kota dari kekacauan multi-semesta.',
        'Seorang pahlawan super bertopeng menyelidiki kriminalitas tersembunyi dan menangkap penjahat di kota Gotham.',
        'Sekelompok pahlawan super terkuat di bumi bersatu untuk menyelamatkan dunia dari ancaman alien dan penjahat.'
    ]
}

df = pd.DataFrame(data_film)

# 2. TF-IDF Setup
stop_words_id = ['untuk', 'di', 'dari', 'oleh', 'yang', 'dan', 'seorang', 'sepasang', 'bernama']
vectorizer = TfidfVectorizer(stop_words=stop_words_id)
tfidf_matrix = vectorizer.fit_transform(df['Sinopsis'])
similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

# 3. Fungsi Rekomendasi + Auto-Correct Typos
def rekomendasi_film(judul_pilihan, jumlah_rekomendasi=2):
    daftar_judul_asli = df['Judul'].tolist()
    
    # Masuk ke proses pengecekan Typo menggunakan difflib
    # n=1 artinya kita cuma ambil 1 hasil yang paling mirip, cutoff=0.4 adalah tingkat toleransi typo (skala 0 sampai 1)
    pencocokan_terdekat = difflib.get_close_matches(judul_pilihan, daftar_judul_asli, n=1, cutoff=0.4)
    
    # JIKA USER TYPO / ADA KATA YANG SEPADAN
    if pencocokan_terdekat:
        judul_terkoreksi = pencocokan_terdekat[0]
        
        # Jika yang diketik user tidak sama persis dengan database (berarti fix typo)
        if judul_pilihan.lower() != judul_terkoreksi.lower():
            print(f"\n🔍 Maksud Anda: '{judul_terkoreksi}'?")
        
        # Ambil indeks film yang sudah dikoreksi
        idx = df[df['Judul'] == judul_terkoreksi].index[0]
        
    else:
        # JIKA SAMA SEKALI TIDAK ADA YANG MIRIP DI DATABASE
        print(f"\n❌ Maaf, film '{judul_pilihan}' tidak ditemukan atau terlalu banyak typo.")
        print("Coba kata kunci lain seperti: Spiderman, Interstellar, atau Conjuring.")
        return

    # Ambil skor kemiripan TF-IDF
    skor_kemiripan = list(enumerate(similarity_matrix[idx]))
    skor_kemiripan = sorted(skor_kemiripan, key=lambda x: x[1], reverse=True)
    
    print(f"\n🎬 Rekomendasi berdasarkan film '{judul_terkoreksi}':")
    print("-" * 55)
    
    count = 0
    for i, skor in skor_kemiripan:
        if i != idx: 
            print(f"👉 {df['Judul'].iloc[i]} (Skor Kemiripan: {skor:.2f})")
            print(f"   Sinopsis: {df['Sinopsis'].iloc[i]}")
            print()
            count += 1
            if count == jumlah_rekomendasi:
                break

# --- JALANKAN PROGRAM ---
print("=================== MOVIE RECOMMENDER AI ===================")
input_judul = input("Masukkan judul film: ")
rekomendasi_film(input_judul)