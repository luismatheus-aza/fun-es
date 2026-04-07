import os
os.system("cls")
arraynum = []
def saudacao(num):
    print(f"{arraynum}")

for num in range(10):
    num = int(input("Digite um número: "))
    arraynum.append(num)
saudacao(num)