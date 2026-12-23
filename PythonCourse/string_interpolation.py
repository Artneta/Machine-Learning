Nama = "Dira"
Umur = 26
Kota = "Makasar"

# Menggunakan f-string
profil = f"Halo, nama saya {Nama}, umur {Umur}, tinggal di kota {Kota}"
print(profil)


# lebih jelas dibandingkan concatenation
profil_lama = "Halo, nama saya " + Nama + ", umur " + str(Umur) + ", tinggal di kota " + Kota
print(profil_lama)

# Contoh lain dari f-string

harga = 100000
jumlah = 4

# Operasi Matematika dalam f-string
total = f"Total: Rp {harga * jumlah:,}"
print(total)
# Method call dalam f-String
nama = "John Doe"
salam = f"Halo {nama.upper()}!"
print(salam)
