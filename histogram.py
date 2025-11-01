import matplotlib.pyplot as plt

# Data dari tabel yang benar
tepi_bawah = [67_899.5, 107_900.5, 147_900.5, 187_900.5, 227_900.5, 267_900.5, 307_900.5]
tepi_atas = [107_900.5, 147_900.5, 187_900.5, 227_900.5, 267_900.5, 307_900.5, 347_900.5]
frekuensi = [16, 15, 11, 4, 2, 0, 1]

# Menghitung lebar setiap kelas
lebar_kelas = [atas - bawah for bawah, atas in zip(tepi_bawah, tepi_atas)]

# Membuat Histogram
plt.figure(figsize=(10, 6))
bars = plt.bar(tepi_bawah, frekuensi,
               width=lebar_kelas,
               align='edge', 
               color='skyblue', 
               edgecolor='black',
               linewidth=1.5)

# Menambahkan nilai frekuensi di atas setiap batang
for bar in bars:
    yval = bar.get_height()
    if yval > 0:  # Hanya tampilkan jika frekuensi > 0
        xval = bar.get_x() + bar.get_width() / 2
        plt.text(xval, yval + 0.3, int(yval), ha='center', va='bottom', 
                fontsize=10, fontweight='bold')

# Menyesuaikan label sumbu X dengan semua tepi kelas
tepi_x_lengkap = tepi_bawah + [tepi_atas[-1]]
plt.xticks(tepi_x_lengkap, 
           [f'{int(x):,}'.replace(',', '.') for x in tepi_x_lengkap],
           rotation=45, ha='right')

# Menambahkan grid untuk kemudahan membaca
plt.grid(axis='y', alpha=0.3, linestyle='--')

plt.title('Histogram Frekuensi Komisi Salesman', fontsize=14, fontweight='bold')
plt.xlabel('Interval Komisi (Rupiah)', fontsize=11)
plt.ylabel('Frekuensi (f)', fontsize=11)
plt.tight_layout()
plt.show()