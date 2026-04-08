import os
import time
os.system("cls")

QUANTIDADE = 3
def logo_senai():
    print("=====   =====")
    print("=== SENAI ===")
    print("=====   =====")

def somar(*nums):
    return sum(nums)

def subtrair(*nums):
    resultado = nums[0]
    for i in nums[1:]:
        resultado -= i
    return resultado

def dividir(*nums):
    resultado = nums[0]
    for i in nums[1:]:
        resultado /= i
    return resultado

def multiplicar(*nums):
    resultado = 0
    for i in nums:
        resultado *= i
    return resultado

def mediar(*nums):
    return sum(nums) / len(nums)

def aprovacao(media):
    if media >= 7:
        print(f"Aprovado!")
    elif media <=4:
        print("Reprovado")
    else:
        print("Recuperação")

print("== Processando Dados")
time.sleep(0.7)

arraynum = []

for i in range(QUANTIDADE):
    num = int(input(f"Digite o {i+1}ª número: "))
    arraynum.append(num)

soma = somar(*arraynum)
diminuir = subtrair(*arraynum)
multiplicacao = multiplicar(*arraynum)
divisao = dividir(*arraynum)
media = mediar(*arraynum)

logo_senai()
print(f"== Exibindo Dados ==")
time.sleep(1)

print(f"Adição: {soma}")
print(f"Subtração: {diminuir}")
print(f"Divisão: {divisao:.2f}")
print(f"Multiplicação: {multiplicacao}")
print(f"Média: {media:.2f}")

aprovacao(media)
