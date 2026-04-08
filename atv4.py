import os
import time
os.system("cls")

def inflacionar_v3(preco):
    return preco * 1.20 if preco >= 100 else preco * 1.10

print("== Solicitando Dados ===")
preco_produto = float(input("Digie o preço do produto: "))

precofinalv3 = inflacionar_v3(preco_produto)

print("\n= Exibindo Dados =")
print(f"Preço final - v3: {precofinalv3}")