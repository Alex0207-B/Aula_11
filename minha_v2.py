import os

nomes = []
pesos = []
total = 0 
c = 0

while True:
    n = input(f'Digite o nome do produto {c+1}: ')

    if n.upper() == 'FIM':
        print('\n======= RESUMO ======= ')
        # print(f'O nome dos produtos informados foram: {nomes}')
        # print(f'O peso dos produtos informados foram: {pesos}')
        break


    os.system('cls')
    peso = float(p)
    nomes.append(n)
    pesos.append(peso)
    
    c = c+1
    total += peso

    p = input(f'Digite o peso do produto {n}: ')

    for indice, nome in enumerate(nomes):
        print(f'Produto {indice+1}: {nome} \npeso: {pesos}')

print(f'\nO total dos produtos informados foram: {total}')
