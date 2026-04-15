import os
import time

# Definindo listas vazias para armazenar os dados dos usuários
nomesarray= []
idadearray = []
alturaarray = []
pesoarray = []
imcarray = []
sobrenomearray = []
classarray = []
recomendacaoarray = []

# Função sem retorno.
def logoSenai():
    os.system("cls || clear")
    print("=== SENAI === ")

def calculo_do_imc(peso,altura):
    return peso / (altura * altura)


# Solicitando os dados dos usuários em um loop
while True:
    logoSenai()
    nome = input("Digite o nome do usuário (ou digite 'sair' para encerrar): ")
    
    # Verificando se o usuário quer sair
    if nome.lower() == 'sair':
        break
    
    sobrenome = str(input("Digite seu sobrenome: "))
    idade = int(input("Digite a idade do usuário: "))
    altura = float(input("Digite a altura do usuário (em metros): "))
    peso = float(input("Digite o peso do usuário (em quilogramas): "))
    
    #calculando IMC
    imc = round(calculo_do_imc(peso, altura), 2)

    imcarray.append(imc)
    
    # Adicionando os dados às listas
    nomesarray.append(nome)
    sobrenomearray.append(sobrenome)
    idadearray.append(idade)
    alturaarray.append(altura)
    pesoarray.append(peso)
    if imc <= 18.5:
        classificacao = "Abaixo do Peso"
        recomendacao = "Vai treinar, comer e dormir. Seu vacilão!"
    elif 18.5 <= imc <25:
        classificacao = "Peso Normal"
        recomendacao =  "Tá na média, nem come, nem fode, só dorme."
    elif 25 <= imc < 30:
        classificacao = "Sobrepeso"
        recomendacao = "Ou você come doritos assistindo netflix, ou vc está em um bulking irado."
    elif 30 <= imc <35:
        classificacao = "Obesidade Grau I"
        recomendacao = "Imenso de gordura ou de músculo?"
    elif 35 <= imc <40:
        classificacao = "Obesidade Grau II"
        recomendacao = "Ronnie coleman ou Thais Carlas?"
    elif imc >= 40:
        classificacao = "Obesidade Grau III"
        recomendacao = "Vai fazer uma bariatrica filho da puta!"
        
    classarray.append(classificacao)
    recomendacaoarray.append(recomendacao)




# Exibindo os dados armazenados
logoSenai()

print("\nDados dos usuários:")

for i in range(len(nomesarray)):
    print(f"Usuário {i+1}:")
    print("Nome:", nomesarray[i])
    print(f"Nome completo:", nomesarray[i], sobrenomearray[i])
    print("Idade:", idadearray[i])
    print("Altura:", alturaarray[i], "metros")
    print("Peso:", pesoarray[i], "quilogramas")
    print(f"IMC (Índice de Massa Corporal):", imcarray[i])
    print(f"Classificação:", classarray[i])
    print(f"Observação:", recomendacaoarray[i])
    print()
    
