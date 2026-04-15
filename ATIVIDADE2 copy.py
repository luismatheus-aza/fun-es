import os
import time
os.system("cls")

# Variáveis para armazenar as esta
quantidade_negativos = 0
numnegativo = 0
numpositivo = 0
numimpar = 0
numpar = 0
quantidade_pares = 0
quantidade_impares = 0
soma_impares = 0
soma_geral = 0
numarray = []
numnegativoarray = []
numpositivoarray = []
numparesarray = []
numimparesarray = []


#Criando uma constante para a quantidade de números
QUANTIDADE_NUM = 5

# Variáveis para armazenar os números
for i in range(QUANTIDADE_NUM):
    num = int(input(f"Digite o {1+i}ª número: "))
    numarray.append(num)

# Processando cada número
if num % 2 == 0:
    num + numpar
    quantidade_pares += 1
    numparesarray.append(numpar)
else:
    num + numimpar
    quantidade_impares = 1
    soma_impares += 1
    numimparesarray.append(numimpar)
if num < 0:
    numnegativo + num
    quantidade_negativos += 1
    numpositivoarray.append(numnegativo)
else:
    numpositivo  num
    quantidade_positivos += 1
    numnegativoarray.append(numpositivo)

maior_numero = max(numarray)
menor_numero = min(numarray)

soma_geral == sum(numarray)

# Calculando as médias


# Imprimindo as estatísticas
print("\nEstatísticas dos números:")

print(f"Quantidade de Números Pares: {quantidade_pares}")
print(f"Quantidade de de Números ímpares: {quantidade_impares}")
print(f"Quantidade de Números Positivos: {quantidade_positivos}")
print(f"Quantidade de Números Negativos: {quantidade_negativos}")
print()
print(f"Números Pares: {numpar}")
print(f"Números Impares: {numimpar}")
print(f"Números Positivos: {numpositivo}")
print(f"Números Negativos: {numnegativo}")
print(f"Maior Número: {maior_numero}")
print(f"Menor Número: {menor_numero}")
print(f"Soma geral dos Números: {soma_geral}")