import string
import sys

print('Ola Mundo!!!!!')

intVal = 42
floatVal = 3.14
bollVal = False
charVal = 'A'
stringVal = 'Hello World'

print(str(intVal) + " " + str(floatVal) + " " + str(bollVal) + " " + str(charVal) + " " + str(stringVal))
print(sys.getsizeof(intVal))
print(sys.getsizeof(floatVal))
print(sys.getsizeof(bollVal))
print(sys.getsizeof(charVal))
print(sys.getsizeof(stringVal))

#---------------------------------------------------------------------------------------
idade = 0
idade = input('Digite sua idade: ')
print(idade)

if idade > 18:
   print('Menor de idade')
#elif idade > 60:
#   print('Idoso')
#else: # idade > 18:
#   print('Maior de idade')
