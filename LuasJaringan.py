#2
luas_lingkaran = lambda jejari: 3.14159 * jejari ** 2

print("===== LUAS LINGKARAN =====")
try:
    jejari = float(input("Masukkan jari-jari lingkaran: "))
    result = luas_lingkaran(jejari)
    print(f"Luas lingkaran dengan jari-jari {jejari} adalah {result:.2f}")
except ValueError:
    print("Input tidak valid, masukkan angka yang benar.")