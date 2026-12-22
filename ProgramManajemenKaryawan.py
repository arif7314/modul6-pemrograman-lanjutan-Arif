class Karyawan:
    bonus_tahunan = 1000000  # Atribut kelas

    def __init__(self, nama, jabatan, gaji):
        self.nama = nama  # Atribut instance
        self.jabatan = jabatan
        self.gaji = gaji

    def total_gaji(self, performa_baik):
        if performa_baik:
            return self.gaji + Karyawan.bonus_tahunan
        else:
            return self.gaji

# Fungsi untuk mengambil input dari pengguna
def buat_karyawan():
    nama = input("Masukkan nama karyawan: ")
    jabatan = input("Masukkan jabatan karyawan: ")
    gaji = int(input("Masukkan gaji karyawan: "))
    return Karyawan(nama, jabatan, gaji)

# Membuat objek karyawan dengan input dari pengguna
karyawan1 = buat_karyawan()
karyawan2 = buat_karyawan()

# Mengambil input performa untuk masing-masing karyawan
performa1 = input(f"Apakah {karyawan1.nama} memiliki performa baik? (yes/no): ").lower() == 'yes'
performa2 = input(f"Apakah {karyawan2.nama} memiliki performa baik? (yes/no): ").lower() == 'yes'

# Menghitung total gaji berdasarkan performa
print(f"{karyawan1.nama} - Total Gaji: {karyawan1.total_gaji(performa1)}")
print(f"{karyawan2.nama} - Total Gaji: {karyawan2.total_gaji(performa2)}")
