gejala_pasien = []

def tanya_gejala(kode_gejala, teks_pertanyaan):
    #Menampilkan pertanyaan(Simulasi predikat pertanyaan/1 di prolog)
    jawaban = input(f"{teks_pertanyaan} (y/t): ").lower()

    #jika jawaban 'y' masukan ke dalam list gejala (simulasi assertz)
    if jawaban == 'y':
        gejala_pasien.append(kode_gejala)

def jalankan_diagnosa():
    print("\n--- Hasil Analisis Sistem ---")

    terdeteksi = False

    if "nyeri_otot" in gejala_pasien and "muntah" in gejala_pasien and "kejang" in gejala_pasien:
        print (">> Anda terdeteksi: Malaria Quartana")
        terdeteksi = True

    if "keringat_dingin" in gejala_pasien and "sakit_kepala" in gejala_pasien and "mimisan" in gejala_pasien and "mual" in gejala_pasien:
        print(">>Anda terdeteksi: malaria Tropika")
        terdeteksi = True

    if not terdeteksi:
        print(">> Tidak terdeteksi penyakit malaria berdasarkan gejala yang Anda masukan")

def main():
    print("=== SISTEM PAKAR DIAGNOSA MALAIA ===")
    print("Jawablah pertanyaan berikut dengan 'y' untuk Ya atau 't' unntuk Tidak.\n")


    tanya_gejala("nyeri_otot", "Apakah Anda merasa nyeri otot?")
    tanya_gejala("muntah", "Apakah Anda muntah-muntah?")
    tanya_gejala("kejang", "Apakah Anda mengalami kejang-kejang?")
    tanya_gejala("mengigil", "Apakah Anda sering mengigil?")
    tanya_gejala("tidak_enak_badan", "Apakah Anda merasa tidak enak badan?")
    tanya_gejala("demam", "Apakah Anda mengalami demam?")

    jalankan_diagnosa()


main()