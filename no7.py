n = 50
F = 18
Fm = 16
L = 20.5   # tepi bawah kelas median
P = 5       # panjang kelas

median = L + ((n/2 - F) / Fm) * P

print(f"Median dari data histogram = {median:.4f}")
