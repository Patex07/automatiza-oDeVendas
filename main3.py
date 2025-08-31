def escolha_modelo():
    while True:
        print('Escolha o modelo desejado:')
        print (' MCS - Camiseta Manga Curta Simples')
        print (' MLS - Camiseta Manga Longa Simples')
        print (' MCE - Camiseta Manga Curta com Estampa')
        print (' MLE - Camiseta Manga Longa com Estampa')
        modelo = input('>>').strip().lower()
        #verifica se a camiseta digita existe
        if modelo not in ('mcs', 'mls', 'mce', 'mle'):
            print('Digite um modelo válido (MCS/MLS/MCE/MLE)')
        #Diz o preco referente a cada modelo de camiseta
        else:
            if modelo == 'mcs':
                preco = 1.8
            elif modelo == 'mls':
                preco = 2.1
            elif modelo == 'mce':
                preco = 2.9
            else:
                preco = 3.2
            return preco

def num_camisetas():
    desconto = 0
    while True:
        #tenta um valor inteiro refente as camiseta, se der valueerror o loop volta ao inicio
        try:
            num = int(input('Digite a quantidade de camisetas desejadas: '))

        except ValueError:
            print ('Valor inválido. Digite um número inteiro.')
            continue
        #verifica a quantidade de camiseta e diz seu respectivo desconto
        if num > 0 and num < 20:
            break
        elif 20 <= num < 200:
            desconto = 0.05
            break
        elif 200 <= num <= 2000:
            desconto = 0.07
            break
        elif 2000 < num <= 20000:
            desconto = 0.12
            break
        elif num > 20000:
            print('Não é aceitamos pedidos nessa quantidade de camisetas. Tente novamente.')
        else:
            print('Digite um valor válido. Tente novamente.')
    #retorna o numero de camisetas e o desconto do numero de camiseta
    return num, desconto

def frete():
    while True:
        print ('Escolha o tipo de frete:')
        print ('1 - Frete por transportadora - R$ 100.00')
        print ('2 - Frete por Sedex - R$200.00')
        print ('0 - Retirar pedido na fábrica - R$0.00')
        frete = int(input('>>'))

        #verifica o tipo de frete e diz seu respectivo valor
        if frete == 1:
            valor = 100
            break
        elif frete == 2:
            valor = 200
            break
        elif frete == 3:
            valor = 0
            break
        else:
            print('Digite um número válido (1/2/0).')
            continue

    return valor

#Codigo principal
print ('Bem vindo a fábrica de camisetas de Rafael Cruz dos Santos')

preco = escolha_modelo()
qtd, desconto = num_camisetas()
frete = frete()
desc = desconto * 100

total = ((preco * qtd)*(1 - desconto)) + frete
# nao entendi se precisava disso, entao nao coloquei: print(f'Modelo: (((preço){preco} * (quantidade){qtd}%) * (desconto){desc}) + (frete){frete}')
print (f'Total: R$ {total}.')
