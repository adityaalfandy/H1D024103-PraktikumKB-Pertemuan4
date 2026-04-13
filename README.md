# Sistem Pakar Diagnosa Kerusakan Laptop Berbasis GUI

## Deskripsi Program

Program ini merupakan **Sistem Pakar Diagnosa Kerusakan Laptop** yang dibuat menggunakan bahasa pemrograman **Python** dengan antarmuka grafis (**GUI**) menggunakan library **Tkinter**.

Sistem ini bekerja dengan menanyakan beberapa gejala kepada pengguna, kemudian berdasarkan jawaban pengguna, sistem akan menentukan kemungkinan kerusakan pada laptop serta memberikan solusi perbaikan yang sesuai.

Program ini menggunakan pendekatan **rule-based system**, yaitu sistem pakar yang menggunakan aturan berbasis pengetahuan (knowledge base) untuk menentukan hasil diagnosa.

---

## Konsep Sistem Pakar yang Digunakan

Sistem pakar pada program ini terdiri dari:

### 1. Knowledge Base (Basis Pengetahuan)

Basis pengetahuan berisi:

* Daftar kerusakan
* Daftar gejala
* Solusi perbaikan

Contoh kerusakan:

* RAM Rusak/Kotor
* Power Supply Lemah
* Overheat
* VGA Bermasalah
* Hardisk/SSD Corrupt

---

### 2. Inference Engine (Mesin Inferensi)

Program menggunakan metode:

Rule-Based Reasoning

Logika yang digunakan:

Jika jumlah gejala yang cocok ≥ 2
Maka kerusakan dianggap terdeteksi


---

# Penjelasan Kode Program

## 1. Import Library

```python
import tkinter as tk
from tkinter import messagebox
```

### Penjelasan:

Kode ini digunakan untuk mengimpor library GUI.

* tkinter → untuk membuat tampilan GUI
* messagebox → untuk menampilkan hasil diagnosa dalam bentuk popup

---

## 2. Database Kerusakan (Knowledge Base)

```python
database_kerusakan = {
    "RAM Rusak/Kotor": ["blue_screen", "bunyi_beep", "layar_blank"],
    "Power Supply/Baterai Lemah": ["mati_total", "restart_sendiri", "nyala_sebentar_mati"]
}
```

### Penjelasan:

Dictionary ini berfungsi sebagai:

Basis pengetahuan sistem pakar

Berisi:

Kerusakan → daftar gejala

Contoh:

RAM Rusak/Kotor memiliki gejala:

* Blue Screen
* Bunyi beep
* Layar blank

---

## 3. Database Solusi

```python
solusi_kerusakan = {
    "RAM Rusak/Kotor": "Cabut RAM, bersihkan pin kuningnya dengan penghapus."
}
```

### Penjelasan:

Dictionary ini digunakan untuk menyimpan:

Solusi dari setiap kerusakan

Sistem akan menampilkan solusi ketika kerusakan terdeteksi.

---

## 4. Daftar Gejala

```python
semua_gejala = [
    ("blue_screen", "Apakah laptop sering mengalami layar biru (Blue Screen)?"),
    ("bunyi_beep", "Apakah terdengar bunyi beep berulang saat dinyalakan?")
]
```

### Penjelasan:

List ini berisi:

* Kode gejala
* Pertanyaan yang akan ditampilkan ke pengguna

Program akan menampilkan pertanyaan satu per satu.

---

# Penjelasan Sistem GUI (Tkinter)

## 5. Membuat Class Aplikasi

```python
class AplikasiPakarLaptop:
```

### Penjelasan:

Class ini digunakan untuk:

Mengelola seluruh aplikasi GUI dan logika sistem pakar.

Di dalam class ini terdapat:

* Tampilan GUI
* Logika pertanyaan
* Logika diagnosa

---

## 6. Fungsi **init**

```python
def __init__(self, root):
```

### Penjelasan:

Fungsi ini adalah:

Constructor class

Digunakan untuk:

* Membuat window utama
* Membuat tombol
* Membuat label
* Mengatur tampilan awal

---

## 7. Tombol Mulai Diagnosa

```python
self.btn_mulai = tk.Button(
    root,
    text="Mulai Diagnosa",
    command=self.mulai_tanya
)
```

### Penjelasan:

Tombol ini digunakan untuk:

Memulai proses diagnosa

Ketika tombol ditekan:

Program akan memanggil fungsi:

mulai_tanya()

---

## 8. Fungsi Menampilkan Pertanyaan

```python
def tampilkan_pertanyaan(self):
```

### Penjelasan:

Fungsi ini digunakan untuk:

Menampilkan pertanyaan berdasarkan urutan gejala.

Jika masih ada pertanyaan:

Program akan menampilkan pertanyaan berikutnya.

Jika pertanyaan sudah habis:

Program akan memproses hasil diagnosa.

---

## 9. Fungsi Jawaban

```python
def jawab(self, respon):
```

### Penjelasan:

Fungsi ini digunakan untuk:

Menyimpan jawaban pengguna.

Jika pengguna memilih:

YA

Maka gejala akan disimpan ke:

gejala_terpilih

---

## 10. Fungsi Proses Diagnosa

```python
def proses_hasil(self):
```

### Penjelasan:

Fungsi ini adalah:

Mesin inferensi sistem pakar.

Langkah-langkah:

1. Menghitung jumlah kecocokan gejala
2. Jika kecocokan ≥ 2
3. Maka kerusakan dianggap terdeteksi
4. Menampilkan solusi

---

## 11. Program Utama

```python
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarLaptop(root)
    root.mainloop()
```

### Penjelasan:

Kode ini digunakan untuk:

Menjalankan aplikasi GUI.

---

# Screenshot Output Program

## 1. Tampilan Awal Program


```
![Tampilan Awal](awal.png)
```

Output:

Program menampilkan tombol:

Mulai Diagnosa

---

## 2. Tampilan Pertanyaan Diagnosa


```
![Pertanyaan Diagnosa](pertanyan.png)
```

Contoh:

Apakah laptop sering mengalami Blue Screen?

## 3. Hasil Diagnosa Laptop

```
![Hasil Diagnosa](akhir.png)
```

---

# Author

Nama: Aditya Alfandy
NIM : H1D024103