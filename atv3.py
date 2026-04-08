import os
import time
os.system("cls")

def inflacao(num):
    aumento = num * 10 / 100
    inflacao = num + aumento
    return inflacao

def inflacao2(num):
    aumento = num * 20 / 100
    inflacao2 = num + aumento
    return inflacao2

preco_produto = int(input("Digite o preço do produto: "))

preco_abaixode100 = inflacao(preco_produto)
preco_acimade100 = inflacao2(preco_produto)

if preco_produto < 100:
    print(f"O produto foi abaixo de 100 (10%) :  {preco_abaixode100}")
elif preco_produto >= 100:
    print(f"O produto foi ifual ou acima de 100 (20%) : {preco_acimade100}")


