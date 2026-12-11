nilai = list(map(int, input().split()))

tertinggi = max(nilai)
terendah = min(nilai)
rata_rata = sum(nilai) / len(nilai)

nilai.sort()

print("Nilai urut :", nilai)
print("Tertinggi :", tertinggi)
print("Terendah :", terendah)
print(f"Rata-rata : {rata_rata:.2f}")