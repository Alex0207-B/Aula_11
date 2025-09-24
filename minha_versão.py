# While TRUE

precos = []
total = 0
c = 0

while True:
    r = input(f'Digite o preço do produto {c+1}: ') 
    
    if r.upper() == 'SAIR': # SAIR
        print('\n======= RESUMO DA COMPRA ======= ')
        print(f'Os preços informados foram: {precos}')
        print(f'Valor total: {total:.2f} ')
        break


    preco = float(r)
    precos.append(preco)
    precos.sort()

    #total = total + preco
    total += preco

    print(preco)

    c = c+1