# Program menghitung gaji bersih karyawan

# Mulai
nama = input("Masukkan nama karyawan: ")
gaji_pokok = float(input("Masukkan gaji pokok: "))

# Proses perhitungan
tunjangan = 0.20 * gaji_pokok
pajak = 0.15 * (gaji_pokok + tunjangan)
gaji_bersih = gaji_pokok + tunjangan - pajak

# Output
print("\n=== Data Gaji Karyawan ===")
print("Nama          :", nama)
print("Gaji Pokok    : Rp", gaji_pokok)
print("Gaji Bersih   : Rp", gaji_bersih)

# Selesai