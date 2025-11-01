import numpy as np
import math

data = [
    23, 30, 20, 27, 44, 26, 35, 20, 29, 29,25, 15, 18, 27, 19, 22, 12, 26, 34, 15,
    27, 35, 26, 43, 35, 14, 24, 12, 23, 31,40, 35, 38, 57, 22, 42, 24, 21, 27, 33  
]

k = 5
xmin = min(data)
xmax = max(data)
lebar = math.ceil((xmax - xmin + 1) / k)
batas_bawah = [xmin + i * lebar for i in range(k)]
batas_atas = [b + lebar - 1 for b in batas_bawah]

frekuensi = []
for i in range(k):
    bawah = batas_bawah[i]
    atas = batas_atas[i]
    f = sum(bawah <= x <= atas for x in data)
    frekuensi.append(f)

xi = [(batas_bawah[i] + batas_atas[i]) / 2 for i in range(k)]
fixi = [frekuensi[i] * xi[i] for i in range(k)]
Fk = np.cumsum(frekuensi)
n = sum(frekuensi)

mean = sum(fixi) / n
print(f"Mean (x̄) = {mean:.2f}\n")

