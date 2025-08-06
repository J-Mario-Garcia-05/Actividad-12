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


    except Exception as e:
        print(f"Ha ocurrido un error: {e}")