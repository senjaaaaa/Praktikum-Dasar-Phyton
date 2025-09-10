usia = int(input("Masukkan usia Anda : "))

if 0 <= usia <= 13:
    kategori = "Anak"
elif 14 <= usia <= 24:
    kategori = "Remaja"
elif 25 <= usia <= 49:
    kategori = "Dewasa"
elif usia >= 50:
    kategori = "Lansia"
else:
    kategori = "Usia tidak valid"
    
print("Kategori usia :", kategori)