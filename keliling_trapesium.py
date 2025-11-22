a = float(input("Masukkan sisi sejajar 1 (a): "))
b = float(input("Masukkan sisi sejajar 2 (b): "))
c = float(input("Masukkan sisi miring 1 (c): "))
d = float(input("Masukkan sisi miring 2 (d): "))
t = float(input("Masukkan tinggi (t): "))

luas = 0.5 * (a + b) * t
keliling = a + b + c + d

print("Luas Trapesium =", luas)
print("Keliling Trapesium =", keliling)