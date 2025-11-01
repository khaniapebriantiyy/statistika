import matplotlib.pyplot as plt
import pandas as pd

# Data dari tabel
intervals = [
    (67900, 107900),
    (107901, 147900),
    (147901, 187900),
    (187901, 227900),
    (227901, 267900),
    (267901, 307900),
    (307901, 347900)
]
frekuensi = [16, 15, 11, 4, 2, 0, 1]

# Hitung frekuensi kumulatif
fk_kurang_dari = []
kumulatif = 0
for f in frekuensi:
    kumulatif += f
    fk_kurang_dari.append(kumulatif)

# Untuk ogive positif (kurang dari), gunakan tepi atas kelas
# Mulai dari tepi atas sebelum kelas pertama (67900 - panjang kelas)
panjang_kelas = 40000  # 107900 - 67900 + 1 = 40001, dibulatkan 40000
tepi_awal = 67900 - 0.5

nilai_kurang_dari = [tepi_awal] + [interval[1] + 0.5 for interval in intervals]
fk_plot = [0] + fk_kurang_dari

print("Tepi Atas Kelas:", nilai_kurang_dari)
print("Frekuensi Kumulatif:", fk_plot)
print("Total Frekuensi:", sum(frekuensi))

# --- Ogive Positif (Kurang Dari) ---
plt.figure(figsize=(10, 6))
plt.plot(nilai_kurang_dari, fk_plot, marker='o', linestyle='-', color='blue', linewidth=2, markersize=8)

# Menambahkan nilai fk pada setiap titik
for i, (x, y) in enumerate(zip(nilai_kurang_dari, fk_plot)):
    plt.text(x, y + 1.5, str(y), ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.title('Ogive Positif (Frekuensi Kumulatif Kurang Dari)', fontsize=14, fontweight='bold')
plt.xlabel('Tepi Atas Kelas (Rupiah)', fontsize=12)
plt.ylabel('Frekuensi Kumulatif', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.ylim(0, max(fk_plot) + 5)

# Format sumbu x
plt.xticks(nilai_kurang_dari, [f'{int(x):,}'.replace(',', '.') for x in nilai_kurang_dari], rotation=45, ha='right')

plt.tight_layout()
plt.show()