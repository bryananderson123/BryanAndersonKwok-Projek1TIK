from termcolor import colored
while True:
    try:
        print(colored("Fibonacci dimulai dari 0","blue",["bold"]))
        angka = int(input("Masukkan angka :"))
        break
    except ValueError:
        print(colored("Error! Masukkan angka yang valid","red",["bold"]))
        continue
fibonacci = [0,1]


if angka > 2:
    for i in range(3,angka+1):
        fibonacci.append(fibonacci[i-2]+fibonacci[i-3])
    print(colored(f"Suku fibonacci ke-{angka} adalah {fibonacci[-1]}","green",["bold"]))
elif angka == 2:
    print(colored(f"Suku fibonacci ke-{angka} adalah 1","green",["bold"]))
elif angka == 1:
    print(colored(f"Suku fibonacci ke-{angka} adalah 0","green",["bold"]))
else:
    print(colored("Error! Masukkan angka yang valid","red",["bold"]))
