# conjunto de dados set
# set tem sua declaração parecida com a do dicionário

frutas = {'maçã', 'banana', 'uva', 'manga', 'laranja'}
print(frutas)
#frutas.add ('morango')
print(frutas)

frutas.remove('manga')
print(frutas)

frutas2 = {'abacaxi', 'pera', 'laranja', 'graviola', 'limão', 'goiaba', 'manga'}

união = frutas.union(frutas2)
print(frutas)
print(frutas2)
print(união)

inter = frutas.intersection(frutas2) # a diretiva .intersection() efetua a comparação entre 2 set's e
                                     # apresenta os valores/elementos igualmente existentes nas duas set's
print(inter)

diferente = frutas.difference(frutas2)  # a diretiva .difference() apresenta os elementos diferentes entre os set's
                                        # sendo que tal diferença significa os elementos de frustas que não estão em
                                        # frutas2
print(diferente)

diferenca = frutas2.difference(frutas)  # a diretiva .difference() apresenta os elementos diferentes entre os set's
                                        # sendo que tal diferença significa os elementos de frustas2 que não estão em
                                        # frutas
print(diferenca)

if 'morango' in frutas:
    print('Existe morango no set Frutas')
elif 'morango' in frutas2:
    print('Existe morango no set Frutas2')
else:
    print('Não existe morango no set Frutas ou Frutas2')

print('Frutas2 é subconjunto de Frutas? ', frutas2.issubset(frutas)) # a diretiva .issubset() apresenta se um dos
                                                                     # conjuntos é um subconjunto do outro

print('Frutas é subconjunto de União? ', frutas.issubset(união)) # a diretiva .issubset() apresenta se um dos
                                                                     # conjuntos é um subconjunto do outro
