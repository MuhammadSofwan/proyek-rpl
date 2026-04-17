# Project Kalkulator Sederhana (Bad Code)

def main():
    print("--- KALKULATOR ---")
    print("1. Tambah, 2. Kurang, 3. Kali, 4. Bagi")
    
    p = input("Pilih: ")
    x = input("Angka 1: ")
    y = input("Angka 2: ")
    
    if p == '1':
        res = float(x) + float(y)
        print("Hasil:", res)
    elif p == '2':
        res = float(x) - float(y)
        print("Hasil:", res)
    elif p == '3':
        res = float(x) * float(y)
        print("Hasil:", res)
    elif p == '4':
        res = float(x) / float(y)
        print("Hasil:", res)
    else:
        print("Salah input!")

main()