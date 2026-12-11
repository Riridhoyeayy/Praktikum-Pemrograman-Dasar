n = int(input())
stok = {}

for i in range(n):
    nama, jumlah = input().split()
    stok[nama] = int(jumlah)

dicari = input()

for nama, jumlah in stok.items():
    print(f"{nama} : {jumlah}")

if dicari in stok:
    print(f"Stok {dicari} saat ini : {stok[dicari]}")
else:
    print(f"Barang {dicari} tidak ada di gudang")