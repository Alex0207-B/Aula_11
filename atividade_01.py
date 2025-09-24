nomes = []
pesos = []
total = 0 
c = 0

while True:
    n = input(f'Digite o nome do produto {c+1}: ')

    if n.upper() == 'FIM':
        print('\n======= RESUMO ======= ')
        print(f'O nome dos produtos informados foram: {nomes}')
        print(f'O peso dos produtos informados foram: {pesos}')
        print(f'O total dos produtos informados fora: {total:.2f}')
        break

    p = input(f'Digite o peso do produto {n}: ')

    peso = float(p)
    nomes.append(n)
    pesos.append(peso)
for indice, nome in enumerate(nomes):
    print(f'Produto {indice+1}: {nome}, peso: {pesos}')

    total += peso

    c = c+1