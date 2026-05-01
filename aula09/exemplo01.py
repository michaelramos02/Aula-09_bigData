def dobro(i):
     return i * 2
def triplo(i):
     return i * 3
def quadrado(i):
     return i ** 2
def metade(i):
     return i / 2




n1 = int(input('Informe um número: '))

print('\n-------- MENU DE OPÇÕES --------- \n[1] - Dobro \n[2] - Triplo \n[3] - Quadrado \n[4] - Metade ')

opcao = int(input('\nEscolha uma opção: '))

match opcao:
    case 1: 
          resposta = dobro(n1)
    case 2: 
          resposta = triplo(n1)
    case 3: 
          resposta = quadrado(n1)
    case 4: 
          resposta = metade(n1)
    case _: 
          print('Opção invalida, tente novamente: ')

print(f'Resultado: {resposta}')
