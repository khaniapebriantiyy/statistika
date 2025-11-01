import matplotlib.pyplot as plt

# Data Titik Tengah dan Frekuensi (Data Harga Rumah)
# Menggunakan 87900 untuk kelas 1 (titik tengah bulat tanpa desimal)
titik_tengah = [87900, 127900.5, 167900.5, 207900.5, 247900.5, 287900.5, 327900.5]
frekuensi = [16, 15, 11, 4, 2, 0, 1]

# --- Membuat Poligon Frekuensi ---
plt.figure(figsize=(12, 7))

# Plot Poligon Frekuensi (hanya titik data aktual)
plt.plot(titik_tengah, frekuensi, 
         marker='o', linestyle='-', color='red', 
         linewidth=2.5, markersize=10, markerfacecolor='red', 
         markeredgecolor='darkred', markeredgewidth=2)

# Menambahkan nilai frekuensi pada setiap titik data
for x, y in zip(titik_tengah, frekuensi):
    plt.text(x, y + 0.8, str(y), ha='center', va='bottom', 
             fontsize=12, fontweight='bold', color='darkred')

# Menyesuaikan sumbu X dengan format ribuan
# Format label: menampilkan dalam ribuan
labels = []
for val in titik_tengah:
    if val == int(val):  # Jika bilangan bulat
        labels.append(f'{int(val):,}'.replace(',', '.'))
    else:  # Jika ada desimal
        labels.append(f'{val:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))

plt.xticks(titik_tengah, labels, rotation=45, ha='right', fontsize=10)

# Menambahkan grid
plt.grid(True, linestyle='--', alpha=0.6, linewidth=0.8)

# Label dan Judul
plt.title('Poligon Frekuensi Harga Rumah di Tasikmalaya', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Titik Tengah Kelas (Rupiah)', fontsize=13, fontweight='bold')
plt.ylabel('Frekuensi (f)', fontsize=13, fontweight='bold')

# Mengatur batas sumbu Y
plt.ylim(-0.5, max(frekuensi) + 3)

# Menambahkan informasi tambahan
info_kelas = [
    "Kelas 1: 67.900 - 107.900 (TM: 87.900)",
    "Kelas 2: 107.901 - 147.900 (TM: 127.900,5)",
    "Kelas 3: 147.901 - 187.900 (TM: 167.900,5)",
    "Kelas 4: 187.901 - 227.900 (TM: 207.900,5)",
    "Kelas 5: 227.901 - 267.900 (TM: 247.900,5)",
    "Kelas 6: 267.901 - 307.900 (TM: 287.900,5)",
    "Kelas 7: 307.901 - 347.900 (TM: 327.900,5)"
]
info_text = " | ".join(info_kelas[:4]) + "\n" + " | ".join(info_kelas[4:])
plt.figtext(0.5, 0.01, info_text, ha='center', fontsize=7, style='italic', 
            color='gray', wrap=True)

plt.tight_layout()
plt.show()

# Menampilkan tabel data
print("=" * 60)
print("TABEL TITIK TENGAH DAN FREKUENSI")
print("=" * 60)
print(f"{'Kelas':<8} {'Interval':<25} {'Titik Tengah':<15} {'Frekuensi':<10}")
print("-" * 60)

intervals = [
    "67.900 - 107.900",
    "107.901 - 147.900",
    "147.901 - 187.900",
    "187.901 - 227.900",
    "227.901 - 267.900",
    "267.901 - 307.900",
    "307.901 - 347.900"
]

for i, (interval, tm, freq) in enumerate(zip(intervals, titik_tengah, frekuensi), 1):
    tm_str = f"{tm:,.1f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    print(f"{i:<8} {interval:<25} {tm_str:<15} {freq:<10}")

print("-" * 60)
print(f"{'TOTAL':<34} {'':<15} {sum(frekuensi):<10}")
print("=" * 60)