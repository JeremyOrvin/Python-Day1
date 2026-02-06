# Program menentukan kategori umur

# Mulai
umur = int(input("Masukkan umur: "))

# Proses seleksi
if umur <= 10:
    kategori = "Anak-anak"
elif umur <= 18:
    kategori = "Remaja"
elif umur <= 35:
    kategori = "Dewasa"
elif umur <= 65:
    kategori = "Parubaya"
else:
    kategori = "Tua"

# Output
print("Kategori umur:", kategori)

# Selesai