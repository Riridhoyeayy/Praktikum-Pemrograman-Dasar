n = int(input())
daftar_kota = []

for i in range(n):
    nama, lintang, bujur = input().split()
    kota = (nama, float(lintang), float(bujur))
    daftar_kota.append(kota)

for nama, lintang, bujur in daftar_kota:
    print(f"{nama} : lintang {lintang}, bujur {bujur}")

print(f"Tujuan pertama : {daftar_kota[0]}")