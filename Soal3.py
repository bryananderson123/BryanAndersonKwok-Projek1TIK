from termcolor import colored


def average(jumlah, banyak):
    return jumlah/banyak


print(colored("Ketik beberapa angka sebanyak yang anda inginkan dengan format berikut:","magenta",["bold"]))
print(colored("angka 1(spasi)angka 2(spasi)angka 3 dan seterusnya","magenta",["bold"]))
print(colored("contoh format yang benar:","green",["bold"]))
print(colored("1 3 5 10 29","green",["bold"]))
     
angka = input("Masukkan angka :")
angkalist = list(map(int,angka.split()))
jumlah = 0
i = 0
while i < len(angkalist):
    jumlah += angkalist[i]
    i+= 1
print(f"Rata-rata = {average(jumlah,len(angkalist))}")
