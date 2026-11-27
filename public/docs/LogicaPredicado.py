#Para todo numero x donde x es par
def cuantificadorUniversal():
    numeros = [2, 4, 6, 8]

    resultado = all(x % 2 == 0 for x in numeros)
    print(resultado)

#Para cualquier x en numero que sea par
def cuantificadorExistencial():
    numeros = [1,3,5,8]

    resultado = any(x % 2 == 0 for x in numeros)
    print(resultado)


def cuantificadorAnidado():
    A = [1,2,3]
    B = [2,4,6]

    resultado = all(any(x < y for y in B)for x in A)
    print(resultado)

#Cada fila tiene al menos un numero positivo
def ejemplo6():
    matriz = [[0,-2,5], [-1,0,-3], [4,7,1]]

    resultado = all(any(x > 0 for x in fila)for fila in matriz)

    print(resultado)
cuantificadorAnidado()