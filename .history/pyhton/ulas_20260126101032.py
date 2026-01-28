jumdata = int(input('jumlah mahasiswa = '))

data = []
plus = 0
for i in range (jumdata):
    if i < jumdata:
        nama = input('nama = ')
        uts = int(input('uts = '))
        uas = int(input('uas = '))
        dota = [
        {'nama': nama, 'uts' : uts, 'uas' : uas}
        ]
        data += dota
    else:
        break
print(data)

for i in data:
    i += 1
    print(nama, uts, uas)