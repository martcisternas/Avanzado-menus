cupDisp = 75
reservaCupos = 0
cancelCupos = 0
historial = 0

while True:
    
    print("===== MENU =====")
    print("1.- Cupos disponibles.")
    print("2.- Realizar Reserva.")
    print("3.- Cancelar Reserva.")
    print("4.- Historial de Reserva.")
    print("5.- Salir")

    try:
        op = int(input("Ingrese una opcion: "))
        if op < 1 or op > 5:
            print("Ingrese una opcion valida entre 1 y 5.")
            continue
    except ValueError:
        print("Ingrese un número valido.")
        continue

    if op == 1:
        print(f"La cantidad de cupos disponibles es de: {cupDisp}")
    
    if op == 2:
        while True:
            try:
                reservaCupos = int(input("Ingrese la cantidad de cupos a reservar: "))
                if reservaCupos <= 0:
                    print("La cantidad de cupos no puede ser menor o igual a 0.")
                    continue

                if reservaCupos > cupDisp:
                    print("Superaste el limite de cupos disponibles.")
                    continue
            except ValueError:
                print("Ingrese un número valido.")
                continue
            cupDisp = cupDisp - reservaCupos
            historial = historial + reservaCupos
            break

    if op == 3:
        while True:
            try:
                cancelCupos = int(input("Ingrese la cantidad de cupos a cancelar: "))
                if cancelCupos <= 0:
                    print("La cantidad de cupos no puede ser igual o menor que 0.")
                    continue

                if cancelCupos > historial:
                    print("La cantidad no puede superar la cantidad máxima de cupos del gimnasio.")
                    continue
            except ValueError:
                print("Ingrese un número valido.")
                continue
            cupDisp = cupDisp + cancelCupos
            historial = historial - cancelCupos
            break
    
    if op == 4:
        print(f"Cantidad de reservas realizadas durante la sesion: {historial}")

    if op == 5:
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break

