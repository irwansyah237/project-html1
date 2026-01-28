jumdata = int(input('jumlah mahasiswa = '))

# data = [
#     {'nama': '', 'uts' : '', 'uas' : ''}
# ]
plus = 0
for i in range (jumdata):
    plus += 1
    if plus < jumdata:
        nama = input('nama = ')
        uts = int(input('uts = '))
        uas = int(input('uas = '))
        data = [
        {'nama': nama, 'uts' : uts, 'uas' : uas}
        ]
    else:
        break
print(data)