# While TRUE

c = 0
while True:
    print(f'{c+1} | Vasco da Gama e NADA mais.')
    r = input('Digite um número: ') #sair
    
    if r.upper() == 'SAIR': # SAIR
        print('Você dicidiu parar.')
        break


    c = c + 1