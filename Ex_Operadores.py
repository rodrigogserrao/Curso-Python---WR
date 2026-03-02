#Exercícios - Capítulo 2: Tipos de Dados e Operações

#Exercício 1

valor1 = 3
valor2 = 8

print('Esta é a soma de 3 + 8 = ', valor1 + valor2)
print('Esta é a subtração de 3 - 8 = ', valor1 - valor2)
print('Esta é a multiplicação de 3 * 8 = ', valor1 * valor2)
print('Esta é a divisão de 3 / 8 = ', valor1 / valor2)

print('')
print('--------------------------------------------------------------------------------------------------------------')
print('')

#Exercício 2

nome = input('Digite seu nome: ')
idade = input('Digite sua idade: ')

print('Olá, ', nome, '! ', 'Você tem ', idade, ' anos.')

print('')
print('--------------------------------------------------------------------------------------------------------------')
print('')

#Exercício 3

base = int(input('Digite a base do triangulo: '))
altura = int(input('Digite a altura do triangulo: '))

area = (base * altura)
perimetro = ((2 * base) + (2 * altura))

print('A área do triangulo é ', area)
print('A base do triangulo é ', perimetro)

print('')
print('--------------------------------------------------------------------------------------------------------------')
print('')

#Exercício 4

print('Vamos converter a temperatura de ºC para ºF')
print('')

celsius = float(input('Qual a temperatura em Celsius a ser convertida para Fahrenheit: '))

farenheit = (((9 * celsius)/5) + 32)

print('A temperatura em ºF é ', farenheit)

print('')
print('--------------------------------------------------------------------------------------------------------------')
print('')

#Exercício 5

print('CALCULE A GORJETA A SER DADA')
print('')
valor_conta =  float(input('Digite o valor da sua conta: '))
gorjeta = float(input('Digite a porcentagem da gorjeta: '))
val_gorjeta = ((valor_conta * gorjeta) /100)

print('O valor de sua conta foi de R$ ', valor_conta)
print('A gorjeta é de ', gorjeta, "%")
print('O valor da gorjeta a ser paga é de R$ ', val_gorjeta)
print('Assim o valor total a ser pago é de R$ ', valor_conta + val_gorjeta)

