def ranking(repartidores):
    if len(repartidores) <= 1:
        return repartidores
    pivote = repartidores[0]
    menores = [x for x in repartidores[1:] if x[1]["paquetes"] < pivote[1]["paquetes"]]
    iguales = [x for x in repartidores[1:] if x[1]["paquetes"] == pivote[1]["paquetes"]]
    mayores = [x for x in repartidores[1:] if x[1]["paquetes"] > pivote[1]["paquetes"]]
    return ranking(mayores) + iguales + ranking(menores)

def buscar(repartidores, buscar):
    for clave in repartidores:
        if clave.lower() == buscar.lower():
            return repartidores[clave]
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

                ordenar = ranking(list(repartidores.items()))
                print("\nRANKING de repartidores:")
                for nombre, datos in ordenar:
                    print(f"\nNombre : {nombre}\tPaquetes: {datos['paquetes']}\tZona: {datos['zona']}")
            case "3":
                if not repartidores:
                    print("No hay repartidores registrados")
                    continue
                buscar_nombre = input("Nombre del repartidor que desea buscar: ")
                resultado = buscar(repartidores, buscar_nombre)
                if resultado:
                    print(f"{buscar_nombre} entregó {resultado["paquetes"]} en la zona {resultado['zona']}")
                else:
                    print("No se encontró ningún repartidor con ese nombre")
            case "4":
                if not repartidores:
                    print("No hay repartidores para mostrar estadísticas")
                    continue
                total_paquetes = sum([datos['paquetes'] for datos in repartidores.values()])
                promedio = total_paquetes / len(repartidores)
                max_paquetes = max([datos['paquetes'] for datos in repartidores.values()])
                min_paquetes = min([datos['paquetes'] for datos in repartidores.values()])
                mayor_repartidor = [nombre for nombre, datos in repartidores.items() if datos["paquetes"] == max_paquetes]
                menor_repartidor = [nombre for nombre, datos in repartidores.items() if datos["paquetes"] == min_paquetes]
                print("\nESTADÍSTICAS:")
                print(f"Total de paquetes entregados: {total_paquetes}")
                print(f"Promedio de paquetes entregados: {promedio:.2f}")
                print(f"Repartidor(es) con más entregas: ): {', '.join(mayor_repartidor)}")
                print(f"Repartidor(es) con menos entrgar: ): {', '.join(menor_repartidor)}")
            case "5":
                print("Saliendo..")
            case __:
                print("Opcion no disponible")

    except Exception as e:
        print(f"Ha ocurrido un error: {e}")