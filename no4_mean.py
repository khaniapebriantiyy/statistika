total_f = 100
total_fx = 18028

mean = total_fx / total_f

print(f"Mean (rata-rata) = {mean:.2f}")

# Konversi ke rupiah (karena satuan puluhan ribu)
print(f"Rata-rata komisi = Rp {mean * 10000:,.0f}")
