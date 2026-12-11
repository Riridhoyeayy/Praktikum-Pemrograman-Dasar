daftar = (input().split(", "))
barang2 = input()
beli = input()

daftar.append(barang2)

if beli in daftar :
    daftar.remove(beli)
else:
    print(beli, "tidak ada di daftar")
print("Daftar belanja :", daftar)
print("Jumlah barang :", len(daftar))