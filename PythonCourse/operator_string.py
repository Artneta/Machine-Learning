# Concatenation (+), menambah string
# Repetition (*), mengulang string sejumlah angka
# Membership (in), mengecek apakah text berada dalam string

nama_depan = "Carlotta"
nama_belakang = "Monteli"
nama_lengkap = nama_depan + " " + nama_belakang # Concetenation itu yang di tengah antara nama depan dan belakang
print(nama_lengkap)
print()

kata = "Sayang "
print(kata * 3) # Repetition, ngulang kata sayang 3 kali

garis = "-"
print(garis * 20) # Mengulang garis - sebanyak 20 kali
print()

kalimat = "Aku sayang frachi"
print("sayang" in kalimat) # True
print("dia" in kalimat) # False
print("frachi" in kalimat) # True
