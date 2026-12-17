# Untuk mengetahui Index string

nama = 'Python'
print(nama[0]) # P (Karakter pertama)
print(nama[1]) # y (Karakter kedua)
print(nama[2]) # t (Karakter ketiga)

nama = 'Python'
print(nama[-1]) # n (Karakter terakhir)
print(nama[-2]) # o (Karakter kedua dari belakang)
print(nama[-3]) # h (Karakter ketiga dari belakang)

nama = 'Python'
print(nama[0:3]) # pyt (Index 0, 1, 2)
print(nama[2:5]) # tho (Index 2, 3, 4)
print(nama[1:4]) # yth (Index 1, 2, 3)

nama = 'Python'
print(nama[:3]) # pyt (dari awal sampai index 2)
print(nama[2:]) # pyt (dari index 2 sampai akhir)
print(nama[:]) # pyt (seluruh string)
