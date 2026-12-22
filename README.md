# Modul Praktikum 6: Pemrograman Lanjutan

Folder ini berisi contoh program Python untuk mengenal tiga cara menyusun program:

1. **Prosedural**: menulis langkah-langkah yang dikerjakan program.
2. **Fungsional**: membagi pekerjaan menjadi fungsi-fungsi yang menerima masukan dan mengembalikan hasil.
3. **Pemrograman Berorientasi Objek (OOP)**: menggabungkan data dan fungsi yang berkaitan ke dalam objek.

Contoh-contohnya menggunakan perhitungan luas segitiga dan pengelolaan data karyawan. README ini ditujukan untuk pemula, jadi tidak perlu khawatir jika istilah-istilah tersebut masih terasa baru.

## Isi folder

| File | Materi | Gambaran singkat |
|---|---|---|
| `Prosedural.py` | Pemrograman prosedural | Meminta alas dan tinggi, lalu menghitung luas segitiga di dalam satu fungsi. |
| `Fungsional.py` | Fungsi dan nilai kembalian | Memisahkan fungsi untuk meminta masukan dan fungsi untuk menghitung luas. |
| `OOP.py` | Class dan objek | Membuat objek segitiga yang menyimpan alas dan tinggi serta dapat menghitung luasnya. |
| `ProgramManajemenKaryawan.py` | OOP dalam contoh sederhana | Menyimpan data karyawan dan menghitung total gaji dengan bonus berdasarkan performa. |

## Persiapan

- Pasang Python 3 di komputer.
- Buka terminal atau Command Prompt di folder project ini.
- Pastikan Python dapat dijalankan dengan perintah `python --version`.

Project ini hanya menggunakan fitur bawaan Python; tidak perlu memasang library tambahan.

## Cara menjalankan

Jalankan satu file pada satu waktu dengan perintah berikut:

```bash
python Prosedural.py
python Fungsional.py
python OOP.py
python ProgramManajemenKaryawan.py
```

Pada Windows, jika perintah `python` tidak dikenali, coba gunakan `py` sebagai gantinya, misalnya `py OOP.py`.

### Apa yang akan terlihat?

- `Prosedural.py` meminta alas dan tinggi **dua kali**, karena fungsi `hitung_luas()` dipanggil dua kali.
- `Fungsional.py` lebih dulu menampilkan hasil untuk nilai alas `5` dan tinggi `10`, lalu meminta nilai lain dari pengguna.
- `OOP.py` langsung menampilkan luas dari dua objek segitiga yang ukurannya sudah ditentukan di dalam program.
- `ProgramManajemenKaryawan.py` meminta nama, jabatan, dan gaji untuk dua karyawan, lalu menanyakan performa masing-masing. Ketik `yes` untuk menyatakan performa baik; jawaban lainnya dianggap bukan `yes`.

## Mengenal materinya

### 1. Prosedural

Di `Prosedural.py`, fungsi `hitung_luas()` mengerjakan beberapa langkah: meminta alas, meminta tinggi, menghitung luas dengan rumus `0.5 * alas * tinggi`, lalu menampilkan hasilnya. Urutan langkah ini mirip instruksi resep: lakukan satu langkah, kemudian langkah berikutnya.

Fungsi tersebut tidak menerima nilai saat dipanggil. Sebaliknya, fungsi meminta nilai sendiri melalui `input()`.

### 2. Fungsi dan nilai kembalian

Di `Fungsional.py`, tugas dibagi menjadi dua fungsi:

- `input_alas_dan_tinggi()` meminta nilai dan mengembalikannya menggunakan `return`.
- `hitung_luas(alas, tinggi)` menerima dua nilai, menghitung luas, lalu mengembalikan hasil.

Nilai yang dikembalikan dapat dipakai lagi, misalnya ditampilkan dengan `print()`. Contoh ini menunjukkan pemisahan tugas menggunakan fungsi; program tetap meminta masukan dari pengguna.

### 3. Class dan objek

Di `OOP.py`, `Segitiga` adalah **class** atau cetak biru. Setiap **objek** yang dibuat dari class itu memiliki alas dan tinggi sendiri.

- `__init__()` dijalankan saat objek dibuat dan menyimpan nilai awalnya.
- `self.alas` dan `self.tinggi` adalah data milik objek.
- `get_luas()` adalah metode (fungsi milik objek) yang menghitung luas berdasarkan data objek tersebut.

Karena itu, `segitiga1` dan `segitiga2` bisa menggunakan metode yang sama tetapi menghasilkan luas berbeda.

### 4. Class karyawan

Di `ProgramManajemenKaryawan.py`, class `Karyawan` menyimpan nama, jabatan, dan gaji. Metode `total_gaji()` mengembalikan gaji pokok, ditambah bonus tahunan sebesar `1.000.000` jika nilai performanya baik.

`bonus_tahunan` adalah **atribut class** yang digunakan bersama. Sementara itu, `nama`, `jabatan`, dan `gaji` adalah **atribut objek** yang nilainya bisa berbeda untuk setiap karyawan.

## Istilah penting

- **Fungsi**: kumpulan instruksi yang dapat dijalankan dengan memanggil namanya.
- **Parameter**: nama untuk nilai yang diterima fungsi, seperti `alas` dan `tinggi`.
- **Argumen**: nilai yang diberikan ketika fungsi dipanggil, seperti `5` dan `10`.
- **`return`**: mengirimkan hasil dari fungsi agar bisa digunakan bagian program lain.
- **Class**: cetak biru untuk membuat objek.
- **Objek**: sesuatu yang dibuat dari class dan dapat memiliki data serta metode.
- **`input()`**: membaca masukan pengguna sebagai teks. `float()` atau `int()` digunakan untuk mengubahnya menjadi angka.

## Ide latihan

1. Ubah nilai alas dan tinggi pada `OOP.py`, lalu amati hasil luasnya.
2. Tambahkan objek segitiga ketiga dengan ukuran yang berbeda.
3. Ubah besar bonus pada `ProgramManajemenKaryawan.py` dan lihat pengaruhnya terhadap total gaji.
4. Coba masukkan angka desimal untuk alas atau tinggi pada contoh luas segitiga.

Selamat belajar dan bereksperimen!