L = 176.5   # tepi bawah kelas modus
p = 9       # lebar kelas
d1 = 1      # f1 - f0
d2 = 1      # f1 - f2

# Hitung modus
modus = L + p * (d1 / (d1 + d2))

print(f"Modus = {modus:.1f}")
print(f"Modus (dalam rupiah) = Rp {modus * 10000:,.0f}")
