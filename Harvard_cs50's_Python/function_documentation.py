## end="" Bisa dipakai untuk memindahkan function yang berada di bawah ke atas
print("=========================")
name = input("What's Your Name: ")
age = input("Your Age: ")
print("Hello, ", end="")
print(name)
print("wow, ", end="")
print(age)

# sep="" Bisa dipakai untuk memindahkan atau menambah isi dari function kemana saja tergantung di mana "ep="" itu taruh
print("=========================")
print("Hello, ", name, sep="I'm ")
print("Age? ", age, sep="LOL my age is ")
print("=========================")
