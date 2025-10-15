#1
def convert_temperature(value, unit):
    if unit == 'C':
        return (value * 9/5) + 32
    elif unit == 'F':
        return (value - 32) * 5/9
    else:
        raise ValueError("Unit harus 'C' atau 'F'")
    
print("===== KONVERSI SUHU =====")
try:
    input_suhu = float(input("Masukkan nilai suhu: "))
    unit = input("Masukkan satuan suhu (Celcius/Fahreinheit) [C/F]: ")
    konversi = convert_temperature(input_suhu, unit)
    if unit.upper() == 'C':
        print(f"{input_suhu}°C = {konversi:.2f}°F")
    elif unit.upper() == 'F':
        print(f"{input_suhu}°F = {konversi:.2f}°C")
    else:
        print("Satuan tidak di kenal")
except ValueError as e:
    print("Terjadi Kesalahan:", e)