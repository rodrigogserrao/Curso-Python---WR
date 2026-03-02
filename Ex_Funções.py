#Exercícios - Capítulo 3: Loops e Decisão (IF, LOOP e WHILE)

# Exercício 1

nome = input('Digite seu nome: ')

def saudar_pessoa(nome):
#    nome = input('Digite seu nome: ')
    print('Olá, ', nome, '!', ' Como você está?')
    return 0
saudar_pessoa(nome)

print('')
print('------------------------------------------------------------------------------------------------------')
print('')

# Exercício 2

def eh_par(val1):
    if val1 % 2 == 0:
        print('O valor digitado é PAR')
        return True
    else:
        print('O valor digitado é IMPAR')
        return False

valor = int(input('Digite um valor: '))
eh_par(valor)

print('')
print('------------------------------------------------------------------------------------------------------')
print('')

# Exercício 3

def calcular_desconto(valor, desconto): # esta variável retorna o valor de desconto e o valor final de uma compra
    val_desc = valor * desconto /100
    val_final = valor - val_desc
    return val_final

valor_princ = float(input('Digite o valor original: '))
desconto = float(input('Digite o % de desconto: '))
val_desc = 0.00

print('')
print('Valor Principal: R$ ', valor_princ)
print('Desconto de ', desconto, '%',)
final = calcular_desconto(valor_princ, desconto)
print('Valor Final: R$ ', final)

print('')
print('------------------------------------------------------------------------------------------------------')
print('')

# Exercício 4

def contar_vogais(palavra):
    vogais = 0
    for letra in palavra:
        if letra in 'aeiou':
            vogais += 1
    return vogais

texto = input('Digite uma palavra: ')
cont = contar_vogais(texto)
print('O seu texto tem ', cont, 'vogais')

print('')
print('------------------------------------------------------------------------------------------------------')
print('')

# Exercício 5


# -------------------- FUNÇÕES -------------------------------------------------

def consultar_saldo(saldo): # esta função recebe o valor do saldo atual
    print('O seu saldo atual é de R$ ', saldo)
    return saldo

def depositar(valor_dep, saldo): # esta função recebe o valor a ser deposito e o saldo atual, retornando o valor ja somado
    final = saldo + valor_dep
    return final

def sacar(valor, saldo): # esta função recebe o valor a ser sacado o saldo atual, retornando o valor ja descontado
    final = saldo - valor
    return final

# ------------------------------ PROGRAMA PRINCIPAL -----------------------------------------------

saldo_inicial = 1000
opção = 0

while opção != 4:
#    os.system('clear')
    print('')
    print('BANCO XXX YYY SSS RRR S/A')
#    print('')
    print('Digite uma opção')
    print('1 - Ver Saldo')
    print('2 - Sacar')
    print('3 - Depositar')
    print('4 - Sair')
    opção = int(input('Opção - '))

    if opção == 1:
        consultar_saldo(saldo_inicial)
        input('Pressione ENTER para continuar')
    elif opção == 2:
        valor_sacar = float(input('Digite o valor a ser sacado - R$ '))
        if valor_sacar > saldo_inicial:
            while valor_sacar > saldo_inicial:
                print('Seu saldo é insuficiente, favor tentar novamente!!!')
                break
        else:
            saldo_inicial = sacar(valor_sacar, saldo_inicial)
            print('Saque Realizado')
            print('Seu saldo atual é de R$ ', saldo_inicial)
            input('Pressione ENTER para continuar')
    elif opção == 3:
        valor_depositar = float(input('Digite o valor a ser depositado - R$ '))
        saldo_inicial = depositar(valor_depositar, saldo_inicial)
        print('Deposito Realizado')
        print('Seu saldo atual é de R$ ', saldo_inicial)
        input('Pressione ENTER para continuar')
