angka = int(input("Masukkan angka :"))
count = 0
persamaan = []
i = 1
while i <= angka:
    if i == angka:
        persamaan.append(i)
        persamaan.append("=")
        count+=i
        i+=1
    else:
        persamaan.append(i)
        persamaan.append("+")
        count += i
        i += 1
print(*persamaan, count)
