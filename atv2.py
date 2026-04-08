import os
import time
os.system("cls")

print("=== Converta um valor em Metro para Centimetro")

def conversao(n1):
    centimetros = n1 * 100
    return centimetros

metro = float(input("Digite um valor em Metro: "))
print("=== Fazendo Conversão == ")
time.sleep(1)

metro_centimentro = conversao(metro)

print(f"O valor em centimetro: {metro_centimentro:.0f}cm")
print("Conversão concluida")