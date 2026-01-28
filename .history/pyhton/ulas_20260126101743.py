jumdata = int(input('jumlah mahasiswa = '))

data = []
hasil = []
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
        nilai_akhir = (uts * 0.4) + (uas * 0.6)
        if nilai_akhir >= 85:
            grade = 'A'
        elif nilai_akhir >= 70:
            grade = 'B'
        elif nilai_akhir >= 55:
            grade = 'C'
        elif nilai_akhir >= 40:
            grade = 'D'
        else:
            grade = 'E'
        doti = [
        {'nama': nama, 'nilai akhir' : nilai_akhir, 'grade' : grade}
        ]
        hasil += doti
    else:
        break
print(data, hasil)

for i in data:
    print(nama, uts, uas)