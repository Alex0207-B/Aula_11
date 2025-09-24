# While TRUE

precos = []
total = 0
c = 0

while True:
    r = input(f'Digite o preço do produto {c+1}: ') 
    
    if r.upper() == 'SAIR': # SAIR
        break


    preco = float(r)
    precos.append(preco)
    precos.sort()

    #total = total + preco
    total += preco

    print(f'Preço: {preco}')
    print(f'Valores: {precos}')

    c = c+1

# EXIBE O RESULTADO
print('\n======= RESUMO DA COMPRA ======= ')
print(f'Preços dos produtos: {precos}')
print(f'Valor total: {total:.2f}')