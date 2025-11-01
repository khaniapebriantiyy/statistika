n = 100
F = 41
Fm = 21
L = 176.5   # tepi bawah kelas median
P = 9       # panjang kelas

median = L + ((n/2 - F) / Fm) * P

print(f"Median = {median:.2f}")
print(f"Median (dalam rupiah) = Rp {median * 10000:,.0f}")
