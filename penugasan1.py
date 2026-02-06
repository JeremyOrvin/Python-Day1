# Input jumlah baris
n = int(input("Masukkan jumlah baris: "))

# Membuat pola segitiga
for i in range(1, n + 1):
    # Spasi di kiri
    print(" " * (n - i), end="")
    # Bintang
    print("* " * i)