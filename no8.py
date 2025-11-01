L = 34.5   # tepi bawah kelas modus
p = 5       # lebar kelas
d1 = 6      # f1 - f0
d2 = 3      # f1 - f2

# Hitung modus
modus = L + p * (d1 / (d1 + d2))

print(f"Modus berat badan = {modus:.2f} kg")
