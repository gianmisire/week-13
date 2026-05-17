data = ('Gian Pratama', '22060001', 'Gunungkidul, DI Yogyakarta')

nama, nim, alamat = data

print("NIM :", nim)
print("NAMA :", nama)
print("ALAMAT :", alamat)

print("NIM :", tuple(nim))

nama_depan = tuple(nama.split()[0][1:])
print("NAMA DEPAN :", nama_depan)

nama_terbalik = tuple(nama.split()[::-1])
print("NAMA TERBALIK :", nama_terbalik)