meme = {
    "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
    "LOL": "Tanggapan umum terhadap sesuatu yang lucu", 
    "ROFL": "Tanggapan terhadap lelucon",
    "SHEESH": "sedikit ketidaksetujuan",
    "CREEPY": "menakutkan, tidak menyenangkan",
    "AGGRO": "untuk menjadi agresif/marah"
}

while True:
    word = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapital semua!): ")
    
    if word in meme.keys():
        print(meme[word])
    else:
        print("tidak ada dalam kamus")
