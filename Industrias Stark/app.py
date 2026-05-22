from heroes import*
from imprimir import *
from validaciones import*
def agregar_heroe(lista:list):
    identidad = input("Ingrese identidad: ")
    while identidad == "":
        identidad = input("Error. Ingrese identidad: ")

    empresa = input("Ingrese empresa (DC Comics / Marvel Comics): ")
    while empresa != "DC Comics" and empresa != "Marvel Comics":
        empresa = input("Error. Ingrese empresa válida: ")

    
    altura = float(input("Ingrese altura: "))
    while altura <= 0:
        altura = float(input("Error. Ingrese altura mayor a 0: "))

    
    peso = float(input("Ingrese peso: "))
    while peso <= 0:
        peso = float(input("Error. Ingrese peso mayor a 0: "))

    genero = input("Ingrese género (M/F/NB): ")
    while genero != "M" and genero != "F" and genero != "NB":
        genero = input("Error. Ingrese género válido: ")


    color_ojos = input("Ingrese color de ojos: ")

    color_pelo = input("Ingrese color de pelo: ")

    fuerza = int(input("Ingrese fuerza: "))
    while fuerza <= 0:
        fuerza = int(input("Error. Ingrese fuerza mayor a 0: "))

    
    inteligencia = input("Ingrese inteligencia: ")

    while inteligencia != "low" and inteligencia != "average" and inteligencia != "good" and inteligencia != "high" and inteligencia != "genius":
        inteligencia = input("Error. Ingrese inteligencia válida: ")

    
    heroe = [
        identidad,
        empresa,
        altura,
        peso,
        genero,
        color_ojos,
        color_pelo,
        fuerza,
        inteligencia
    ]


    lista.append(heroe)
def agregar_heroe(lista:list):

    nombre = input("Ingrese nombre: ")

    while nombre == "":

        nombre = input("Error. Ingrese nombre: ")


    identidad = input("Ingrese identidad: ")

    while identidad == "":

        identidad = input("Error. Ingrese identidad: ")


    empresa = input("Ingrese empresa (DC Comics / Marvel Comics): ")

    while empresa != "DC Comics" and empresa != "Marvel Comics":

        empresa = input("Error. Ingrese empresa válida: ")


    altura = input("Ingrese altura: ")

    while validar_float(altura) == False or float(altura) <= 0:

        altura = input("Error. Ingrese altura válida: ")

    altura = float(altura)


    peso = input("Ingrese peso: ")

    while validar_float(peso) == False or float(peso) <= 0:

        peso = input("Error. Ingrese peso válido: ")

    peso = float(peso)


    genero = input("Ingrese género (M/F/NB): ")

    while genero != "M" and genero != "F" and genero != "NB":

        genero = input("Error. Ingrese género válido: ")


    color_ojos = input("Ingrese color de ojos: ")

    color_pelo = input("Ingrese color de pelo: ")


    fuerza = validar_ingreso_rangoint(1,100,"Ingrese fuerza")


    inteligencia = input("Ingrese inteligencia: ")

    while inteligencia != "low" and inteligencia != "average" and inteligencia != "good" and inteligencia != "high" and inteligencia != "genius":

        inteligencia = input("Error. Ingrese inteligencia válida: ")


    heroe = [
        nombre,
        identidad,
        empresa,
        altura,
        peso,
        genero,
        color_ojos,
        color_pelo,
        fuerza,
        inteligencia
    ]


    lista.append(heroe)
def eliminar_heroe(lista:list,nombre:str):

    dato_a_eliniar = 0
    for i in range(len(lista)):
        for j in range(len(lista[0])):
            if nombre == lista[i][j]:
                dato_a_eliniar = i
    lista.pop(dato_a_eliniar)

                
#print(lista_heroes)
eliminar_heroe(lista_heroes,'Iron Man')


def ordernar_por_nombre(lista:list,indice:int):
    
    for i in range( len(lista)-1 ):
        for j in range(i+1 ,len(lista)):
            if lista[i][indice] > lista[j][indice]:
                # swap
                print(lista[i][indice])
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux   

#ordernar_por_nombre(lista_heroes,0)
#imprimir_matriz(lista_heroes)
#mostrar_heroes(lista_heroes)
def elemento_maximo_indice(lista:list,indice:int):
    maximo = lista[0][indice]
    datos_max =[]
    for i in range(len(lista)):
            
            if lista[i][indice] > maximo:
                maximo = lista[i][indice]

                maximo_guardado = lista[i]
    datos_max= maximo_guardado

    return datos_max


def elemento_minnimo_indice(lista:list,indice:int):
    maximo = lista[0][indice]
    datos_min = []
    for i in range(len(lista)):
            
            if lista[i][indice] > maximo:
                maximo = lista[i][indice]

                maximo_guardado = lista[i]
    datos_min.append(maximo_guardado)
    datos_min = maximo_guardado

    return datos_min




    




