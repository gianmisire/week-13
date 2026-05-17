fname = input("Enter a file name: ")
fhand = open(fname)

jam_count = dict()

for baris in fhand:
    if baris.startswith("From "):
        bagian = baris.split()
        waktu = bagian[5]
        jam = waktu.split(":")[0]
        jam_count[jam] = jam_count.get(jam, 0) + 1

lst = list()

for key, val in jam_count.items():
    lst.append((key, val))

lst.sort()

for key, val in lst:
    print(key, val)
    