harga_belanjaan ={'Beras' : 12000, 'Minyak' : 17000, 'Telur' : 24000, 'Gula' : 15000, 'Kopi' : 20000}

total_harga = sum(harga_belanjaan.values())

print("Total harga belanjaan")
print(f"- Beras : Rp{harga_belanjaan['Beras']}")
print(f"- Minyak : Rp{harga_belanjaan['Minyak']}")
print(f"- Telur : Rp{harga_belanjaan['Telur']}")
print(f"- Gula : Rp{harga_belanjaan['Gula']}")
print(f"- Kopi : Rp{harga_belanjaan['Kopi']}")
print("\nTotal harga belanjaan semuanya : Rp", total_harga)