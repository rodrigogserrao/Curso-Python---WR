#Listas são como arrays e deve ser o nome da variável = []
# ou seja a lista deve estar entre [] colchetes
# os valores da lista devem estar separados por , virgula


lista = [1, 2, 3, 4, 5]
lista2 = [8, 9, 10, 11]
for num in lista:
    print(num)

print(lista)

#listando o conteúdo da posição 3 do array e não o valor 3 lembrando que a posição se inicia em 0
print(lista[3])

for num in lista:
    print(num)

for n1 in range(len(lista)):
    print(n1)

for num in lista:
    print(num)

lista.append(6)
for num in lista:
    print(num)

# a instrução append() inclui um valor no array escolhido

lista.extend(lista2)  # .extend() serve para juntar duas listas em uma só
for num in lista:
    print(num)

lista.insert(2, 10) # .insert(posição, valor) serve para inserir um valor x em uma posição y
print(lista)

lista.pop(2) # .pop(posição) serve para excluir um valor que se encontra na posição x
print(lista)

lista.remove(8) # .remove(valor) serve para remover um valor x da lista sendo que se houver mais de um
                # valor igual na lista somente vai ser apagado o primeiro, mantendo-se os demais, assim
                # se necessário apagar mais valores iguais devemos repetir a instrução .remove(valor)
print(lista)

#lista.clear()   # .clear() serve para apagar todo o conteúdo da lista indicada
#print(lista)

print('Vamos visualizar o elemento da posição 4 da lista:  ', lista[4]) # neste caso podemos visualizar um valor
                                                                        # expecífico da lista
print('O último elemento da lista é: ', lista[-1])  # o [-1] na lista significa o último elemento registrado nela
print('O último elemento da lista é: ', lista[len(lista)-1]) # também pode ser utilizado o len()-1 para se encontrar
                                                             # o último elemento da lista
print('Técnica de Slicing que printa elementos da posição 3 até 5: ', lista[3 : 5])
# neste caso a técnica de slicing vai apresentar os elementos da lista que estão na posição 3 até 5 oi seja de x até y
# sendo que tal se apresenta com a instrução - variável[3 : 5] sendo que este não inclui a última
# posição, razão pela qual não apresenta o valor contido na posição 5 apenas da 3 e 4

print('O valor x (8) existe na lista?', 8 in lista)     # neste caso vai haver uma pesquisa se o valor
print('O valor x (10) existe na lista?', 10 in lista)   # desejado existe na lista devolvendo True ou False

lista3 = ['carro', 1.25]   # esta é uma lista multi variável, ou seja, tem string e valor float
print(lista3)

lista.append(lista3)    # neste caso foi incluido ou apensado a lista3 na lista, assim incluindo uma
                        # lista dentro de outra lista, sendo que sempre vai para o final da lista mãe
print(lista)

