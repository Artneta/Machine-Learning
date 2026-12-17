# Mengonversi tipedata menjadi tipedata yang diinginkan

nama = input("Masukan Nama Anda: ")
print("Hallo", nama)

umur_teks = input("Masukan Umur Anda: ")
umur = int(umur_teks)
bo_umur = bool(umur)
str_umur = str(umur)
print("Umur Anda:", umur)
print("TipeData:", type(umur)) # mengkonversi menjadi tipedata Integer]
print("TipeData:", type(bo_umur)) # mengkonversi menjadi tipedata Boolean]
print("TipeData:", type(str_umur)) # mengkonversi kembali menjadi tipedata String]


# str(nama_variable)
# bool(nama_variable)
# int(nama_variable)
# float(nama_variable)
