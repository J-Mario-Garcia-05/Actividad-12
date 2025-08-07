def ranking(repartidores):
    if len(repartidores) <= 1:
        return repartidores
    pivote = repartidores[0]
    menores = [x for x in repartidores if x < pivote]
    iguales = [x for x in repartidores if x == pivote]
    mayores = [x for x in repartidores if x > pivote]
    return ranking(mayores) + iguales + ranking(menores)
def buscar(repartidores, buscar):
    for repartidor in repartidores:
        if repartidor == buscar:
            return repartidor
    return None

repartidores = {}
opcion = "0"
while opcion != "5":
    print("==MENÚ MENSAJERIA==")
    print("1.Registrar repartidores")
    print("2.Mostrar registro y ranking")
    print("3.Buscar repartidor")
    print("4.Mostrar estadísticas")
    print("5.Salir")
    opcion = input("Selecciona una opcion: ")
    try:
        match opcion:
            case "1":
                cantidad = int(input("Cantidad de repartidors que desea ingresar: "))
                if cantidad < 0:
                    print("La cantidad ingresada debe ser mayor a 0")
                    continue
                for i in range(cantidad):
                    nombre = input("Nombre del repartidor: ")
                    if nombre in repartidores:
                        print("Error: el nombre ya existe, intente uno diferente")
                        i -= 1
                    else:
                        paquetes = int(input("\tCantidad de paquetes ingresados: "))
                        if paquetes < 0:
                            print("\tLa cantidad de paquetes entregados debe ser mayor a 0")
                            i -= 1
                        else:
                            zona = input("\tZona: ")
                            repartidores[nombre] = {
                                "paquetes": paquetes,
                                "zona": zona
                            }
            case "2":
                if not repartidores:
                    print("No hay repartidores registrados")
                    continue
                print("Repartidores registrados:")
                for repartidor, datos in repartidores.items():
                    print(f"\nNombre : {repartidor}\tPaquetes: {datos['paquetes']}\tZona: {datos['zona']}")
                ranking = ranking(list(repartidores.items()))
                for repartidor, datos in ranking.items():
                    print(f"\nNombre : {repartidor}\tPaquetes: {datos['paquetes']}\tZona: {datos['zona']}")
            case "3":
                if not repartidores:
                    print("No hay repartidores registrados")
                    continue
                buscar = input("Nombre del repartidor que desea buscar: ")

    except Exception as e:
        print(f"Ha ocurrido un error: {e}")