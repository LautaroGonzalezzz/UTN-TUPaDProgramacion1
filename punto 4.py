energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = "" 
forcegeo = 0
perder = False
menu = 0
while True:
    nombre_agente = input("Ingresa tu nombre: ").strip()
    if nombre_agente.isalpha():
        nombre_agente = nombre_agente.capitalize()
        while True:
            if cerraduras_abiertas < 3:
                if energia > 0 or tiempo > 0 or alarma == False and energia > 3:
                    menu = input(f"""\n==== Menu ====\n
Energia: {energia}
Tiempo: {tiempo}
Cerraduras abiertas: {cerraduras_abiertas}
¿Que quiere hacer Agente {nombre_agente}?\n
1- Forzar cerradura (costo: -20 energía, -2 tiempo)
2- Hackear panel (costo: -10 energía, -3 tiempo)
3- Descansar (costo: +15 energía (máx 100)\n
Elige una opcion (1-3): """)
                    if menu.isdigit():
                        menu = int(menu)
                        if menu == 1:
                            energia = energia - 20
                            tiempo = tiempo - 2
                            forcegeo = forcegeo + 1
                            if forcegeo == 3:
                                alarma = True
                                print("¡ALARMA ACTIVADA, la cerradura se trabo!")
                            else:
                                if energia <= 40 and alarma == False:
                                    print("\nCUIDADO, te queda poca energia, hay riesgo de que actives la alarma\n")
                                    while True:
                                        riesgo = input("Elige un numero 1-2-3 para intentar abrir la cerradura: ")
                                        if riesgo.isdigit():
                                            riesgo = int(riesgo)
                                            if riesgo == 3:
                                                print("¡FALLASTE, se activo la alarma!")
                                                alarma = True
                                                break
                                        else:
                                            ("Ingresa solo un numero de las opciones")
                                else:
                                    if alarma == True:
                                        print("\nNo lograste abrir la cerradura\n")
                                        
                                    else:
                                        cerraduras_abiertas = cerraduras_abiertas + 1
                                        print("\nForzaste una cerradura\n")
                                        
                        elif menu == 2:
                            forcegeo = 0
                            energia = energia - 10
                            tiempo = tiempo - 3
                            for i in range(4):
                                print("Hackeando....")
                                codigo_parcial += "A"
                            print("\nHackeo completado")
                            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                                cerraduras_abiertas = cerraduras_abiertas + 1
                                print("\nSe abrio una cerradura")
                        elif menu == 3:
                            forcegeo = 0
                            tiempo = tiempo - 1
                            if alarma == True:
                                energia = energia - 10
                            else:
                                energia = energia + 15
                                if energia >= 100:
                                    energia = 100
                                    print("Alcanzaste la energia maxima")
                        else:
                            print("\nElige entre 1-3\n")
                    else:
                        print("\nElige entre 1-3\n")
                else:
                    print("El sistema se bloqueo")
                    perder = True
                    break
            else:
                print("¡GANASTE, abriste la boveda!")
                break
        if perder == True:
            print("PERDISTE")
    else:
        print("\nEl nombre tienen que ser solo letras\n")
    if perder == True or menu != 0:
        break