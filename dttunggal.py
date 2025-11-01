from statistics import mean, median, multimode

data = [
    23, 30, 20, 27, 44, 26, 35, 20, 29, 29,
    25, 15, 18, 27, 19, 22, 12, 26, 34, 15,
    27, 35, 26, 43, 35, 14, 24, 12, 23, 31,
    40, 35, 38, 57, 22, 42, 24, 21, 27, 33
]

rata_rata = mean(data)

nilai_tengah = median(data)

# multimode() digunakan karena bisa ada lebih dari satu modus
modus_data = multimode(data)

print("Data:", data)
print(f"\nMean   = {rata_rata:.2f}")
print(f"Median = {nilai_tengah}")
print(f"Modus  = {modus_data}")
