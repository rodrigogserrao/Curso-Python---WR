# Dicionário, forma de alocação de dados, como uma matriz/estrutura do C

info = {
    'nome': 'Zezé',
    'idade': 45,
    'cidade': "Porto Alegre"
}   # foi criado o primeiro dicionário com os dados acima, este deve estar entre chaves {}

print(info)
print(info['nome'])

info['nome'] = [["Zeze", "Silva"], 'João', 'Pedro', 'Maria'] # aqui foram incluidos mais dados no campo nome
print(info['nome'] [0] [1])

#info.pop('cidade') # .pop serve para excluir um campo, neste caso cidade
#print (info)

removido = info.pop('cidade') # .pop serve para excluir um campo, neste caso cidade, mas envia seus dados retornado
                              # para a variável removido os dados/campo excluidos
print ('removido: ', removido, info)


del info['idade'] # del variável[campo] também serve para excluir o campo, neste caso idade
print(info)

info['pais'] = 'Brasil' # neste caso houve a inclusão do campo Pais e a inclusão do registro Brasil nele
print(info)

info['pais'] = 'Canada'
print(info)

info['pais'] = ['Portugal', 'Itália', 'França', 'Brasil'] # aqui foram incluidos mais dados no campo pais
var = info['pais']
var.append('Sudão') # com .append foi incluido na lista o nome Sudão, o qual posteriormente foi repassado
info['pais'] = var  # para a biblioteca no campo pais, assim incluindo o pais ao final da lista
print(info['pais'])

info['pais'].append('USA') # esta é outra forma de efetuar a inclusão de mais um registro no campo
print(info['pais'])

# metodo para tratar strings

print(info['nome'][1].upper())   # o método .upper() vai tornar o registro em maiscula

info.clear()
print(info)

del info # deletamos o dicionário info por inteiro

info = {
    'altura': 1.8,
    'peso': 70
}
print(info)
info['peso'] = [60, 85, 90, 76, 84]

print('peso', info.get('peso', 'Campo não encontrado'))  # neste caso .get('campo', 'valor em caso de não encontrar'), neste
                                                  # caso o .get faz uma busca para ver se existe o campo,
                                                  # e em caso negativo retorna valor pré definido
info.clear()
if info.get('peso', 'sem valor') == 'sem valor':
    info['peso'] = int(input('Digite um peso: '))
    print(info ['peso'])

#    print('Defina um valor')
else:
    print('Valor encontrado', info)

