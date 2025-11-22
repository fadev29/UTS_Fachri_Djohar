a = int(input("Masukkan suku awal (a): "))
d = int(input("Masukkan beda (d): "))
n = int(input("Masukkan jumlah suku (n): "))

print("Deret Aritmatika:")
for i in range(n):
    suku = a + i * d
    print(suku, end=" ")