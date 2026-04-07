import os
import time
os.system("cls")

def mediar(n1, n2, n3):
    QUANTIDADE_NOTA = 3
    soma = n1 + n2+ n3
    media = soma / QUANTIDADE_NOTA
    return media

def verificar_resultado(media):
    if media > 7:
        resultado = "Aprovado"
    else:
        resultado = "Reprovado"
    return resultado

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = mediar(nota1, nota2, nota3)
resultado = verificar_resultado(media)
print(f"Média: {media}")
print(f"Resultado: {resultado}")



