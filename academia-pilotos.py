cantPilotos = 0
nivVuelo = 0
comGalactico = 0
cadEstelar = 0
cont = 0

print("Academia de Pilotos Estelares")
while True:
    
    try:
        cantPilotos = int(input("Ingrese cantidad de pilotos a ingresar: "))

        if cantPilotos <= 0:
            print("¡Número inválido! Ingresa un entero positivo para continuar el entrenamiento.")
            continue
    except ValueError:
        print("¡ERROR!, ingrese un numero valido para continuar el entrenamiento.")
        continue
    break

while cont < cantPilotos:
    
        nomPiloto = str(input("Ingrese el nombre del piloto: "))
        if len(nomPiloto) < 6 or " " in nomPiloto:
            print("El nombre debe tener al menos 6 caracteres y no incluir espacios.")
            continue
        else:
            while True:
                try:
                    nivVuelo = int(input("Ingrese el nivel de vuelo del piloto: "))
                    if nivVuelo <= 0:
                        print("¡Error de calibración! Ingresa un número entero positivo para el nivel de vuelo.")
                        continue
                except ValueError:
                    print("¡Error de calibracion!, ingrese un numero valido para el nivel de vuelo.")
                    continue
                break

            if nivVuelo > 40:
                comGalactico = comGalactico + 1 
            elif nivVuelo <= 40:
                cadEstelar = cadEstelar + 1

        cont = cont+1

print(f"¡La flota estelar cuenta con {comGalactico} Comandantes Galácticos y {cadEstelar} Cadetes Estelares! ¡Prepárense para despegar!")
    
    
    

    
