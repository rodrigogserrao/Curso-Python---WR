#Exercícios - Capítulo 3: Loops e Decisão (IF, LOOP e WHILE)

# Exercício 1

idade = int(input('Qual a sua idade?'))

if idade >= 16:
    print('Como você é maior de 16 anons, você pode votar!!!')
else:
    print('Infelizmente você é menor de 16 anos e não pode votar')

print('')
print('--------------------------------------------------------------------------------------------------')
print('')

# Exercício 2


for c in range(1, 11):
    print(c)

print('')
print('--------------------------------------------------------------------------------------------------')
print('')

# Exercício 3

numero = int(input('Digite um número inteiro: '))

if numero % 2 == 0:
    print('O número digitado foi', numero, 'sendo que ele é PAR')
else:
    print('O número digitado foi', numero, 'sendo que ele é IMPAR')

print('')
print('--------------------------------------------------------------------------------------------------')
print('')

# Execício 4

valor1 = 0
valor2 = 0

for c in range(1, 101):
    valor1 = valor1 + c
    valor2 = c
    print(c, valor2, valor1)

print('')
print('--------------------------------------------------------------------------------------------------')
print('')

# Exercício 5

import os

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
        print('Seu saldo é de R$ ', saldo_inicial)
        input('Pressione ENTER para continuar')
    elif opção == 2:
        valor_sacar = float(input('Digite o valor a ser sacado - R$ '))
        if valor_sacar > saldo_inicial:
            while (valor_sacar > saldo_inicial):
                print('Saldo Insuficiente, tente novamente')
                input('Pressione ENTER para continuar')
                break
        else:
            saldo_inicial = saldo_inicial - valor_sacar
            print('Saque Realizado')
            print('Seu saldo atual é de R$ ', saldo_inicial)
            input('Pressione ENTER para continuar')
    elif opção == 3:
        valor_depositar = float(input('Digite o valor a ser depositado - R$ '))
        saldo_inicial = saldo_inicial + valor_depositar
        print('Deposito Realizado')
        print('Seu saldo atual é de R$ ', saldo_inicial)
        input('Pressione ENTER para continuar')
