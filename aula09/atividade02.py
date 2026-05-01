import os
from auxiliar.operacoesAritimeticas import soma, subtracao, multiplicacao, divisao

os.system('cls')
n1 = int(input('Informe um número: '))
n2 = int(input('Informe outro número: '))

print('\n-------- MENU DE OPÇÕES --------- \n[1] - Soma \n[2] - Subtração \n[3] - Multiplicação \n[4] - Divisão ')

opcao = int(input('\nEscolha uma opção: '))


match opcao:
    case 1: 
          resposta = soma(n1, n2)
    case 2: 
          resposta = subtracao(n1, n2)
    case 3: 
          resposta = multiplicacao(n1, n2)
    case 4: 
          resposta = divisao(n1, n2)
    case _: 
          resposta = 'Opção invalida, tente novamente'

print(f'Resultado: {resposta}')