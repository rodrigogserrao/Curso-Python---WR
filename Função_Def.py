def contas_diferentes(lista):               # esta é a definição de uma função, sen def nome da variável
                                            # e depois entre parenteses () vai inofrmado o que vai ser recebido,
                                            # se uma lista, uma variável char, int, flot ou outra coisa
    print('Minha primeira função', lista)

    numeros_diferentes = []
    for numero in lista:  # interações * N numeros da lista
        encontrado = False
        for numero_diferente in numeros_diferentes:
            if numero == numero_diferente:
                encontrado = True
                break
        if encontrado == False:
            numeros_diferentes.append(numero)


    return len(numeros_diferentes)

def num_dif(lista):
    numeros_diferentes = []

    for numero in lista:  # interações * N numeros da lista
        if numero not in numeros_diferentes:
            numeros_diferentes.append(numero)
    return len(numeros_diferentes)

def contas(lista):
    numeros_diferentes = set(lista)
    return len(numeros_diferentes)

def contas_dif(lista):
    numeros_diferentes = set(lista)
    return len(set(lista))

# foram apresentadas diversas formas de implementar uma mesma
# função demonstrando como com o tempo o DEV vai melhorando
# sua escrita e definindo formas mais economicas de processamento
# e de uso da memória

#print(contas_diferentes([1,2,3,4,5,1,3,6]))

#contas_diferentes([1,2,3])

numeros = [1,2,3,4,5,1,3,6]
print(contas_diferentes(numeros))
print(num_dif(numeros))
print(contas(numeros))
print(contas_dif(numeros))
