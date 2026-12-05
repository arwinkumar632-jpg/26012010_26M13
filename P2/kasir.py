# Kasir.py
# Tugas 1: Kasir dengan diakon yang di ketik pengguna dalam persen

#input
nama = input("Nama barang: ")
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = float(input("Diskon (%): "))

# Proses
total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

# Output
print(f"{nama} x{jumlah}")
print(f"Total  : Rp{total:,.0f}")
print(f"Diskon : Rp{diskon:,.0f}")
print(f"bayar  : Rp{bayar:,.0f}")
