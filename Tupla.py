# A tupla é um elemnto constante, ou seja, seus valores declarados serão imutaveis, mesmo de uma
# variável constante em linguagem C

# a declaração de valores de uma tupla ocorre entre parenteses () e não colchetes [] como na lista

tupla = (1, 2, 3, 4, 5, 6, 7)
print(tupla)
print('Acessando o elemnto da posição 3 da tupla: ', tupla[3]) # neste caso o valor x tem que estar entre []
print('Acessando o último elemnto da registrado na tupla: ', tupla[-1]) # acessando o último elemento registrado
print('Slicing - apresentar elementos da posição 3 até 6 da tupla: ', tupla[3:6]) # lembrando que a ultima posição
                                                                                # informada não é inclusa na listagem

print('O valor 6 consta da tupla?: ', 6 in tupla) # pesquisa se o valor x consta da tupla ( x in tupla )
print('O valor 6 não consta da tupla?: ', 6 not in tupla) # pesquisa se o valor x não consta da tupla ( x not in tupla )


var = [1, 2, 3, 4, 5, 6, 7]
var.append(10)
var.extend([20, 30, 40])
print(var)

var = tuple(var)  # transformou uma variável lista em uma tupla
print(var)
