def validar_numeroint(cadena:str):
    '''    

    Parámetro:
    cadena -> texto ingresado por el usuario

    La función:
    recorre cada carácter de la cadena, verifica que cada carácter esté entre 0 y 9
    si encuentra letras o símbolos devuelve False

    Retorna:
    True  si todos los caracteres son números
    False  si hay caracteres qque no vann


    
    
    '''

    retorno = True

    for i in range(len(cadena)):

        if cadena[i] < "0" or cadena[i] > "9":

            retorno = False

    return retorno

#print(validar_numeroint('4355'))


def validar_float(cadena:str):

    retorno = True
    punto = 0

    for i in range(len(cadena)):

        if cadena[i] == ".":

            punto += 1

        elif cadena[i] < "0" or cadena[i] > "9":

            retorno = False

    if punto > 1:

        retorno = False

    return retorno


def validar_ingreso_rangoint(min:int,max:int,mensaje:str)->int:

    opcion = input(mensaje + f" ({min}-{max}): ")

    while validar_numeroint(opcion) == False or int(opcion) < min or int(opcion) > max:

        opcion = (input("ERRORr!! " + mensaje + f" ({min}-{max}): "))
    opcion = int(opcion)


    return opcion

#print(validar_ingreso_rangoint(1,1000,"ingrese un numero:"))

def validar_ingreso_rangofloat(min:int,max:int,mensaje:str)->int:
    '''
    Parámetros:
    min -> valor mínimo permitido
    max -> valor máximo permitido
    mensaje -> texto que verá el usuario al pedir el dato



    pedimos un dato por input validemos que este entre los rangos que nos pide y validamos con funcion validarnumeroint()
    

    retorna el dato función retorna el dato casteado a float
    '''

    opcion = input(mensaje + f" ({min}-{max}): ")

    while validar_numeroint(opcion) == False or float(opcion) < min or float(opcion) > max:

        opcion = (input("ERRORr!! " + mensaje + f" ({min}-{max}): "))
    opcion = float(opcion)


    return opcion