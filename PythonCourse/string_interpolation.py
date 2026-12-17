Nama = "Dira"
Umur = 26
Kota = "Makasar"

# Menggunakan f-string
profil = f"Halo, nama saya {Nama}, umur {Umur}, tinggal di kota {Kota}"
print(profil)


# lebih jelas dibandingkan concatenation
profil_lama = "Halo, nama saya " + Nama + ", umur " + str(Umur) + ", tinggal di kota " + Kota
print(profil_lama)
