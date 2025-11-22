nama = input("Masukkan Nama Pelanggan: ")
total = float(input("Masukkan Total Belanja: "))

if total <= 300000:
    diskon = 0.05 * total
elif total < 500000:
    diskon = 0.05 * total
elif total < 1000000:
    diskon = 0.10 * total
else:
    diskon = 0.20 * total

setelah_diskon = total - diskon

print("\n=== STRUK BELANJA ===")
print("Nama Pelanggan :", nama)
print("Total Belanja  :", total)
print("Diskon         :", diskon)
print("Total Setelah Diskon :", setelah_diskon)