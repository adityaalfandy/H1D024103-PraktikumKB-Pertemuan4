import tkinter as tk
from tkinter import messagebox

database_kerusakan = {
    "RAM Rusak/Kotor": ["blue_screen", "bunyi_beep", "layar_blank"],
    "Power Supply/Baterai Lemah": ["mati_total", "restart_sendiri", "nyala_sebentar_mati"],
    "Overheat (Panas Berlebih)": ["kipas_berisik", "bodi_panas", "mati_mendadak"],
    "VGA Bermasalah": ["layar_bergaris", "warna_kacau", "driver_crash"],
    "Hardisk/SSD Corrupt": ["gagal_booting", "loading_lambat", "bunyi_klik"]
}

solusi_kerusakan = {
    "RAM Rusak/Kotor": "Cabut RAM, bersihkan pin kuningnya dengan penghapus, lalu pasang kembali.",
    "Power Supply/Baterai Lemah": "Cek kabel charger/power. Coba nyalakan tanpa baterai (langsung colok charger).",
    "Overheat (Panas Berlebih)": "Bersihkan kipas dan ventilasi dari debu. Ganti thermal paste prosesor.",
    "VGA Bermasalah": "Update driver VGA. Jika masih sama, ada kemungkinan IC VGA rusak.",
    "Hardisk/SSD Corrupt": "Segera backup data penting. Disarankan ganti HDD lama dengan SSD."
}

semua_gejala = [
    ("blue_screen", "Apakah laptop sering mengalami layar biru (Blue Screen)?"),
    ("bunyi_beep", "Apakah terdengar bunyi beep berulang saat dinyalakan?"),
    ("layar_blank", "Apakah mesin nyala tapi layar tetap hitam/blank?"),
    ("mati_total", "Apakah laptop mati total dan tidak ada lampu indikator menyala?"),
    ("restart_sendiri", "Apakah laptop sering me-restart sendiri secara tiba-tiba?"),
    ("nyala_sebentar_mati", "Apakah laptop bisa nyala sebentar lalu mati lagi?"),
    ("kipas_berisik", "Apakah suara kipas terdengar sangat berisik/kencang?"),
    ("bodi_panas", "Apakah bodi bagian bawah terasa sangat panas?"),
    ("mati_mendadak", "Apakah laptop mati mendadak saat menjalankan program berat?"),
    ("layar_bergaris", "Apakah muncul garis-garis aneh pada layar?"),
    ("warna_kacau", "Apakah warna pada layar terlihat kacau/bercak?"),
    ("driver_crash", "Apakah sering muncul notifikasi Display Driver Stopped Responding?"),
    ("gagal_booting", "Apakah gagal masuk ke Windows (Gagal Booting)?"),
    ("loading_lambat", "Apakah proses loading terasa sangat lambat?"),
    ("bunyi_klik", "Apakah terdengar bunyi klik/krek kasar dari dalam laptop?")
]

class AplikasiPakarLaptop:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Teknisi Laptop")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar Diagnosa Laptop", font=("Arial", 12), wraplength=450, justify="center")
        self.label_tanya.pack(pady=30)

        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_mulai.pack(pady=10)

        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=10, bg="#2196F3", fg="white", command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=10, bg="#f44336", fg="white", command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=20)
        self.btn_tidak.pack(side=tk.LEFT, padx=20)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for kerusakan, syarat in database_kerusakan.items():
            kecocokan = len([s for s in syarat if s in self.gejala_terpilih])
            
            if kecocokan >= 2:
                hasil.append(kerusakan)

        if hasil:
            teks_kesimpulan = ""
            for h in hasil:
                teks_kesimpulan += f"[{h}]\nSolusi: {solusi_kerusakan[h]}\n\n"
        else:
            teks_kesimpulan = "Tidak terdeteksi kerusakan spesifik berdasarkan gejala yang Anda pilih."

        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{teks_kesimpulan}")

        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("500x250")
    app = AplikasiPakarLaptop(root)
    root.mainloop()