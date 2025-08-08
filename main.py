def Menu():
    print("-MENU-")
    print("1. Ingresar participante")
    print("2. Mostrar participante ordenados por nombre")
    print("3. Mostrar participantes ordenados por edad")
    print("4. Salir")

def quick_sort(lista):
    if len(lista) <= 1: #len = longitud de la lista
        return lista

    pivote = lista[0]
    menores = [x for x in lista[1:] if x < pivote] #1: = empezar desde la posicion 1(ingnorando la posicion 0) para adelante
    iguales = [x for x in lista if x == pivote] # x for x = la primera x es el valor que se va a agregar a la nueva lista y la segunda es para recorrer los valores de la lista
    mayores = [x for x in lista[1:] if x> pivote]

    return quick_sort(menores) + iguales + quick_sort(mayores)

participantes = {}
listaParticipantes = []
while True:

    Menu()
    opcion = int(input("Ingrese la opcion: "))

    match opcion:
        case 1:

            cantidad_participantes=int(input("Cuantos participantes desea ingresar? "))

            for i in range(cantidad_participantes):

                codigoParticipante = i+1
                noDorsal = int(input("Ingrese el Dorsal: "))
                nombre = input("Ingrese el nombre: ")
                edad = int(input("Ingrese el edad: "))
                categoria = input("Ingrese el categoria: ")
                print(" ")

                participantes[codigoParticipante] = {
                    "noDorsal": noDorsal,
                    "nombre": nombre,
                    "edad": edad,
                    "categoria": categoria,
                }

        case 2:

            if len(participantes) != 0:
                listaParticipantes.append(participantes.items())
                ordenarNombre= quick_sort(listaParticipantes)
                print(ordenarNombre)
            else:
                print("No hay participantes")





