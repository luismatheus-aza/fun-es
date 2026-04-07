import os
os.system("cls")

quantidade_num = 2

def informacao(numero):
    if numero % 2==0:
        print("Número Par")
    else:
        print("Número Impar")

numero = int(input("Digite um número: "))
informacao(numero)