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
        nilai_akhir = (UTS * 0.4) + (UAS * 0.6)
    else:
        break
print(data)

for i in data:
    print(nama, uts, uas)