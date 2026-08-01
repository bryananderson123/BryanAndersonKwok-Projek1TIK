from termcolor import colored
while True:
    try:
        angka = int(input("Masukkan angka :"))
        break
    except ValueError:
        print(colored("Error! Masukkan angka yang valid", "red",["bold"]))
        continue
data = []
count = 1
if angka == 0:
    print(colored("0! = 1", "green",["bold"]))
elif angka > 0:
    for i in range(1,angka+1):
        count *= i
        if i == angka:
            data.append(i)
            data.append("=")
        else:
            data.append(i)
            data.append("X")
    print(colored(f"{angka}! = {' '.join(map(str,data))} {count}", "green",["bold"]))
else:
    print(colored("Error! Faktorial hanya bisa dihitung untuk angka positif", "red",["bold"]))
