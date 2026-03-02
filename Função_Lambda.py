quadrado = lambda x: x ** 2
print(quadrado(5))

verifica_par = lambda x: x % 2 == 0
print(verifica_par(4))
print(verifica_par(5))

dicionario = {
    'a': 2,
    'b': 3,
    'c': 4,
    'd': 5,
}

filtrar_par = lambda dic: {chave: valor for chave, valor in dic.items() if valor % 2 == 0}
print(filtrar_par(dicionario))

lista = [5, 10, 15, 20, 25, 30]
#filtrar_par_lista = lambda list: {valor for  valor in list if valor % 2 == 0}
#print(filtrar_par_lista(lista))

#                                   filtrar_par                  (lista)
print((lambda list: {valor for  valor in list if valor % 2 == 0})(lista))
print((lambda list: [valor for  valor in list if valor % 2 == 0])(lista))