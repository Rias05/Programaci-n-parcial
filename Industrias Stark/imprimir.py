def mostrar_heroes(lista:list):

    for i in range(len(lista)):

        print(
            f"\nNombre: {lista[i][0]}"
            f"\nIdentidad: {lista[i][1]}"
            f"\nEmpresa: {lista[i][2]}"
            f"\nAltura: {lista[i][3]} cm"
            f"\nPeso: {lista[i][4]} kg"
            f"\nGénero: {lista[i][5]}"
            f"\nColor de ojos: {lista[i][6]}"
            f"\nColor de pelo: {lista[i][7]}"
            f"\nFuerza: {lista[i][8]}"
            f"\nInteligencia: {lista[i][9]}"
            f"\n------------------------"
        )
def mostrar_heroe(heroe:list):

    print("\nNombre:", heroe[0],
        "\nIdentidad:", heroe[1],
        "\nEmpresa:", heroe[2],
        "\nAltura:", heroe[3],
        "\nPeso:", heroe[4],
        "\nGénero:", heroe[5],
        "\nColor ojos:", heroe[6],
        "\nColor pelo:", heroe[7],
        "\nFuerza:", heroe[8],
        "\nInteligencia:", heroe[9],
        "\n-------------------")
def mostrar_menu():

    print("\n===== MENÚ DE HÉROES =====")
    print("1 - Mostrar todos los héroes")
    print("2 - Agregar héroe")
    print("3 - Eliminar héroe por nombre")
    print("4 - Ordenar héroes por nombre")
    print("5 - Ver héroe más alto")
    print("6 - Ver héroe más fuerte")
    print("7 - Ver héroe menos pesado")
    print("8 - Salir")

def imprimir_matriz(lista:list):
    for i in range(len(lista)):
        for j in range(len(lista[0])):
            print(f"{lista[i][j]}\n")


