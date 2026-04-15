import os
import time
os.system("cls")

# Variáveis para armazenar as estatísticas
quantidade_positivos = 0
quantidade_negativos = 0
numnegativo = 0
numpositivo = 0
numimpar = 0
numpar = 0
quantidade_pares = 0
quantidade_impares = 0
soma_geral = 0
numarray = []
numnegativoarray = []
numpositivoarray = []
numparesarray = []
numimparesarray = []

def calculando_media_geral(sumarray, lenarray):
    return sumarray / lenarray

#Criando uma constante para a quantidade de números
QUANTIDADE_NUM = 6

# Variáveis para armazenar os números
for i in range(QUANTIDADE_NUM):
    num = int(input(f"Digite o {1+i}ª número: "))
    numarray.append(num)
    # Processando cada número
    if num % 2 == 0:
        numpar = num
        quantidade_pares += 1
        numparesarray.append(numpar)
    else:
        numimpar = num
        quantidade_impares += 1
        numimparesarray.append(numimpar)
    if num < 0:
        numnegativo = num
        quantidade_negativos += 1
        numnegativoarray.append(numnegativo)
    else:
        numpositivo = num
        quantidade_positivos += 1
        numpositivoarray.append(numpositivo)
    
    maior_numero = max(numarray)
    menor_numero = min(numarray)

    soma_geral = sum(numarray)
    somapar = sum(numparesarray)
    somaimpar = sum(numimparesarray)
    
    quantidade_impares_media = len(numimparesarray)
    quantidade_pares_media = len(numparesarray)
    
    media_geral = calculando_media_geral(sum(numarray), len(numarray))
    media_impares = somaimpar / quantidade_impares
    media_pares = somapar / quantidade_pares



# Calculando as médias
# Imprimindo as estatísticas
print("\nEstatísticas dos números:")

print(f"Quantidade de Números Pares: {quantidade_pares}")
print(f"Quantidade de de Números ímpares: {quantidade_impares}")
print(f"Quantidade de Números Positivos: {quantidade_positivos}")
print(f"Quantidade de Números Negativos: {quantidade_negativos}")
print()
print(f"Números Pares: {numparesarray}")
print(f"Números Impares: {numimparesarray}")
print(f"Números Positivos: {numpositivoarray}")
print(f"Números Negativos: {numnegativoarray}")
print(f"Maior Número: {maior_numero}")
print(f"Menor Número: {menor_numero}")
print(f"Média dos Números inseridos: {media_geral:.2f}")
print(f"Média dos Números Impares: {media_impares}")
