import math

# Data mentah
data = [
    23, 30, 20, 27, 44, 26, 35, 20, 29, 29,
    25, 15, 18, 27, 19, 22, 12, 26, 34, 15,
    27, 35, 26, 43, 35, 14, 24, 12, 23, 31,
    40, 35, 38, 57, 22, 42, 24, 21, 27, 33
]

# Tentukan jumlah kelas
k = 5
xmin, xmax = min(data), max(data)
lebar = math.ceil((xmax - xmin + 1) / k)  # lebar kelas

# Bentuk interval kelas
kelas = [(xmin + i * lebar, xmin + (i + 1) * lebar - 1) for i in range(k)]

# Hitung frekuensi (fi), titik tengah (xi), dan fi·xi
fi = [sum(a <= x <= b for x in data) for a, b in kelas]
xi = [(a + b) / 2 for a, b in kelas]
fixi = [f * x for f, x in zip(fi, xi)]

# Frekuensi kumulatif
Fk = [sum(fi[:i+1]) for i in range(k)]
n = sum(fi)

# Rumus: x̄ = Σ(fi·xi) / Σfi
mean = sum(fixi) / n
print(f"Mean = {mean:.2f}")
