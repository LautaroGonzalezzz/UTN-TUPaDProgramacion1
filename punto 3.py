lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""
while True:
    nombre = input("Ingresa tu nombre de operador: ")
    if not nombre.isalpha():
        print("Ingresa solo letras en el nombre")
    else:
        while True:
            opcion = input("""\n==== Agenda de turnos ====\n
1- Reservar turno
2- Cancelar turno
3- Ver agenda del dia
4- Ver resumen general
5- Cerrar sistema\n
Elige una opcion (1-5): """)
            if opcion.isdigit():
                opcion = int(opcion)
                if opcion == 1:
                    turno = input("""\n==== Reservar turno ====\n
1- Lunes
2- Martes\n
Elegi una opcion (1 o 2): """)
                    if turno.isdigit():
                        turno = int(turno)
                        if turno == 1:
                            while True:
                                print("\n==== Turno Lunes ====\n")
                                nombre = input("Ingresa el nombre del paciente: ")
                                if nombre.isalpha():
                                    nombre = nombre.capitalize()
                                    if nombre != lunes1 and nombre != lunes2 and nombre != lunes3 and nombre != lunes4:
                                        if lunes1 == "":
                                            lunes1 = nombre
                                            print("\nTurno ingresado correctamente\nNombre ingresado en el PRIMER turno del lunes")
                                            break
                                        elif lunes2 == "":
                                            lunes2 = nombre
                                            print("\nTurno ingresado correctamente\nNombre ingresado en el SEGUNDO turno del lunes")
                                            break
                                        elif lunes3 == "":
                                            lunes3 = nombre
                                            print("\nTurno ingresado correctamente\nNombre ingresado en el TERCER turno del lunes")
                                            break
                                        elif lunes4 == "":
                                            lunes4 = nombre
                                            print("\nTurno ingresado correctamente\nNombre ingresado en el CUARTO turno del lunes")
                                            break
                                        else:
                                            print("\nNo hay turnos disponibles el dia Lunes")
                                            break
                                    elif nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                                        print("\nEl nombre ya esta registrado en un turno del dia Lunes")
                                        while True:
                                            reescribir = input("\n¿Queres ingresar un nuevo nombre?(S/N): ").lower()
                                            if reescribir == "n":
                                                break
                                            elif reescribir == "s":
                                                break
                                            else:
                                                print("Ingrese S o N")
                                        if reescribir == "n":
                                            break
                                        else:
                                            continue
                                else:
                                    print("Ingrese solo letras")
                        elif turno == 2:
                            while True:
                                print("\n==== Turno Martes ====\n")
                                nombre = input("Ingresa el nombre del paciente: ")
                                if nombre.isalpha():
                                    nombre = nombre.capitalize()
                                    if nombre != martes1 and nombre != martes2 and nombre != martes3:
                                        if martes1 == "":
                                            martes1 = nombre
                                            print("Turno ingresado correctamente\nNombre ingresado en el PRIMER turno del Martes")
                                            break
                                        elif martes2 == "":
                                            martes2 = nombre
                                            print("Turno ingresado correctamente\nNombre ingresado en el SEGUNDO turno del Martes")
                                            break
                                        elif martes3 == "":
                                            martes3 = nombre
                                            print("Turno ingresado correctamente\nNombre ingresado en el TERCER turno del Martes")
                                            break
                                        else:
                                            print("No hay turnos disponibles el dia Martes")
                                            break
                                    elif nombre == martes1 or nombre == martes2 or nombre == martes3:
                                        print("El nombre ya esta registrado en un turno del dia Martes")
                                        while True:
                                            reescribir = input("\n¿Queres ingresar un nuevo nombre?(S/N): ").lower()
                                            if reescribir == "n":
                                                break
                                            elif reescribir == "s":
                                                break
                                            else:
                                                print("Ingrese S o N")
                                        if reescribir == "n":
                                            break
                                        else:
                                            continue
                                else:
                                    print("Ingrese solo letras")
                        else:
                            print("ERROR, Ingrese un numero(1 o 2)")
                    else:
                        print("ERROR, elige una opcion(1 o 2)")
                elif opcion == 2:
                    cancelar = input("""\n==== Cancelar turno ====\n
1- Lunes
2- Martes\n
Elegi una opcion (1 o 2): """)
                    if cancelar.isdigit():
                        cancelar = int(cancelar)
                        if cancelar == 1:
                            while True:
                                print("\n==== Cancelar turno dia Lunes ====\n")
                                nombre = input("Ingrese nombre del paciente: ")
                                if nombre.isalpha():
                                    nombre = nombre.capitalize()
                                    if nombre == lunes1:
                                        lunes1 = ""
                                        print("El paciente fue eliminado correctamente. PRIMER turno del dia Lunes, liberado")
                                        break
                                    elif nombre == lunes2:
                                        lunes2 = ""
                                        print("El paciente fue eliminado correctamente. SEGUNDO turno del dia Lunes, liberado")
                                        break
                                    elif nombre == lunes3:
                                        lunes3 = ""
                                        print("El paciente fue eliminado correctamente. TERCER turno del dia Lunes, liberado")
                                        break
                                    elif nombre == lunes4:
                                        lunes4 = ""
                                        print("El paciente fue eliminado correctamente. CUARTO turno del dia Lunes, liberado")
                                        break
                                    else:
                                        print("El paciente no existe en ningun turno del dia Lunes")
                                        while True:
                                            reescribir = input("¿Queres ingresar un nuevo nombre de paciente?(S/N): ").lower()
                                            if reescribir == "s":
                                                break
                                            elif reescribir == "n":
                                                break
                                            else:
                                                print("Ingrese S o N")
                                        if reescribir == "n":
                                            break
                                        else:
                                            continue
                                else:
                                    print("Ingrese solo letras")
                        elif cancelar == 2:
                            while True:
                                print("\n==== Cancelar turno dia Martes ====\n")
                                nombre = input("Ingrese nombre del paciente: ")
                                if nombre.isalpha():
                                    nombre = nombre.capitalize()
                                    if nombre == martes1:
                                        martes1 = ""
                                        print("El paciente fue eliminado correctamente. PRIMER turno del dia Martes, liberado")
                                        break
                                    elif nombre == martes2:
                                        martes2 = ""
                                        print("El paciente fue eliminado correctamente. SEGUNDO turno del dia Martes, liberado")
                                        break
                                    elif nombre == martes3:
                                        martes3 = ""
                                        print("El paciente fue eliminado correctamente. TERCER turno del dia Martes, liberado")
                                        break
                                    else:
                                        print("El paciente no existe en ningun turno del dia Martes")
                                        while True:
                                            reescribir = input("¿Queres ingresar un nuevo nombre de paciente?(S/N): ").lower()
                                            if reescribir == "s":
                                                break
                                            elif reescribir == "n":
                                                break
                                            else:
                                                print("Ingrese S o N")
                                        if reescribir == "n":
                                            break
                                        else:
                                            continue
                                else:
                                    print("Ingrese solo letras")
                        else:
                            print("ERROR, elige una opcion(1 o 2)")
                    else:
                        print("ERROR, elige una opcion(1 o 2)")
                elif opcion == 3:
                    print("\n==== Agenda del dia ====\n")
                    print("--- Lunes ---\n")
                    if lunes1 == "":
                        print("Primer Turno: Vacio")
                    else:
                        print(f"Primer Turno: {lunes1}")
                    if lunes2 == "":
                        print("Segundo Turno: Vacio")
                    else:
                        print(f"Segundo Turno: {lunes2}")
                    if lunes3 == "":
                        print("Tercer Turno: Vacio")
                    else:
                        print(f"Tercer Turno: {lunes3}")
                    if lunes4 == "":
                        print("Cuarto Turno: Vacio")
                    else:
                        print(f"Cuarto Turno: {lunes4}")
                    print("\n--- Martes ---\n")
                    if martes1 == "":
                        print("Primer Turno: Vacio")
                    else:
                        print(f"Primer Turno: {martes1}")
                    if martes2 == "":
                        print("Segundo Turno: Vacio")
                    else:
                        print(f"Segundo Turno: {martes2}")
                    if martes3 == "":
                        print("Tercer Turno: Vacio")
                    else:
                        print(f"Tercer Turno: {martes3}")
                elif opcion == 4:
                    print("\n==== Resumen General ====\n")
                    turnos_lunes = 0
                    turnos_martes = 0
                    if lunes1 != "":
                        turnos_lunes += 1
                    if lunes2 != "":
                        turnos_lunes += 1
                    if lunes3 != "":
                        turnos_lunes += 1
                    if lunes4 != "":
                        turnos_lunes += 1
                    if martes1 != "":
                        turnos_martes += 1
                    if martes2 != "":
                        turnos_martes += 1
                    if martes3 != "":
                        turnos_martes += 1
                    print(f"""---Turnos Ocupados---\n
Lunes: {turnos_lunes}
Martes: {turnos_martes}""")
                    libres_lunes = 4 - turnos_lunes
                    libres_martes = 3 - turnos_martes
                    print(f"""\n---Turnos Libres---
Lunes: {libres_lunes}
Martes: {libres_martes}\n""")
                    if turnos_lunes > turnos_martes:
                        print("El dia con mas turnos es el Lunes")
                    elif turnos_martes > turnos_lunes:
                        print("El dia con mas turnos es el Martes")
                    else:
                        print("Los dos dias tienen la misma cantidad de turnos")
                elif opcion == 5:
                    print("\nAdios\n")
                    break
                else:
                    print("ERROR, ingresa un numero dentro de las opciones (1-5)")
            else:
                print("ERROR, ingresa un numero dentro de las opciones (1-5)")
    if opcion == 5:
        break
    else:
        continue