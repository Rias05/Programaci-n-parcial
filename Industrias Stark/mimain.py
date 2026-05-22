
from imprimir import*
from heroes import *
from app import *
mostrar_menu()
opcion = int(input("ingrese la opcion; "))


while opcion != 8:

    
    opcion = int(input("\nIngrese una opción: "))

    if opcion == 1:

        mostrar_heroes(lista_heroes)

    elif opcion == 2:
        
        
        print("Agregar héroe")
        agregar_heroe(lista_heroes)

    elif opcion == 3:
        nombre = input("nombre ddel hheroe a elimiar")
        eliminar_heroe(lista_heroes,nombre)
        print("Eliminado ")

    elif opcion == 4:
        ordernar_por_nombre(lista_heroes,0)
        print("Ordenar héroes")

    elif opcion == 5:

        heroe_mas_alto = elemento_maximo_indice(lista_heroes,3)

        mostrar_heroe(heroe_mas_alto)

    elif opcion == 6:

        heroe_mas_fuerte = elemento_maximo_indice(lista_heroes,8)

        mostrar_heroe(heroe_mas_fuerte)

    elif opcion == 7:

        heroe_menos_pesado = elemento_minnimo_indice(lista_heroes,4)

        mostrar_heroe(heroe_menos_pesado)

    elif opcion == 8:

        print("Saliendo del programa...")

    else:



        print("Opción inválida")



print('salites del programa')