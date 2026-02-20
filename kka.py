# Program Kasir Sederhana - Diskon 40% untuk Member

# 1. Input nama pembeli
nama = input("Masukkan nama pembeli: ")

# 2. Input total belanja
total_belanja = float(input("Masukkan total belanja: "))

# 3. Input status member
status = input("Apakah pembeli member? (ya/tidak): ")

# 4. Proses perhitungan
if status.lower() == "ya":
    diskon = total_belanja * 40 / 100   # diskon 40%
    total_bayar = total_belanja - diskon
else:
    diskon = 0
    total_bayar = total_belanja

# 5. Output
print("\n===== STRUK PEMBAYARAN =====")
print("Nama Pembeli      :", nama)
print("Total Belanja     :", total_belanja)
print("Status Member     :", status)
print("Diskon            :", diskon)
print("Total yang dibayar:", total_bayar)