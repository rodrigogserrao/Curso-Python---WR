import random
valor = random.randint(1,10)

chute = 0
print('Chute um valor de 1 a 10')

while chute != valor:
    chute = int(input('Qual a seu chute? '))
    if chute == valor:
        print('Você acertou em cheio, PARABÉNS!!!!')
        break
    elif chute > valor:
        print('Você deve escolher um valor menor...')
    else:
        print('Voce deve escolher um valor maior .....')
