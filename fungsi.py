import math

def hitung_lingkaran(r):
    luas = math.pi * (r ** 2)
    keliling = 2 * math.pi * r
    return luas, keliling
jari_jari = 7
luas, keliling = hitung_lingkaran(jari_jari)

print(f"Jari-jari : {jari_jari}")
print(f"Luas lingkaran : {luas:.2f}")
print(f"Keliling lingkaran : {keliling:.2f}")