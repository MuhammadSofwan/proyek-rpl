# Project Kalkulator Sederhana dengan Prinsip Clean Code

def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Kesalahan: Tidak bisa membagi dengan nol.")
    return a / b

def ambil_angka(pesan):
    """Validasi input agar selalu berupa angka (Prinsip DRY)."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka! Coba lagi.")

def tampilkan_menu():
    print("\n--- KALKULATOR CLEAN CODE ---")
    print("1. Tambah\n2. Kurang\n3. Kali\n4. Bagi\n5. Keluar")

def main():
    # Menggunakan dictionary untuk menghindari tumpukan if-else (Clean Logic)
    operasi = {
        "1": ("Penjumlahan", tambah),
        "2": ("Pengurangan", kurang),
        "3": ("Perkalian", kali),
        "4": ("Pembagian", bagi)
    }

    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (1-5): ")

        if pilihan == "5":
            print("Terima kasih!")
            break

        if pilihan in operasi:
            nama_op, fungsi = operasi[pilihan]
            
            # Input yang tervalidasi
            num1 = ambil_angka("Masukkan angka pertama: ")
            num2 = ambil_angka("Masukkan angka kedua: ")

            try:
                hasil = fungsi(num1, num2)
                print(f"Hasil {nama_op}: {hasil}")
            except ValueError as e:
                print(e)
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()