Vida_del_Gladiador = 100 
Vida_del_Enemigo = 100  
Pociones_de_Vida = 3
Daño_base_Ataque_Pesado = 15
Daño_base_del_enemigo = 12 
Turno_Gladiador = True
while True:
    nombre = input("Ingresa el nombre del GLadiador: ").strip()
    if nombre.isalpha():
        nombre = nombre.capitalize()
        while True:
            if Vida_del_Enemigo > 0 and Vida_del_Gladiador > 0:
                if Turno_Gladiador == False:
                    Vida_del_Gladiador = Vida_del_Gladiador - Daño_base_del_enemigo
                    print("\n¡El enemigo te atacó por 12 puntos de daño!\n")
                    Turno_Gladiador = True
                elif Turno_Gladiador == True:
                    menu = input(f"""\n------ Arena ------\n
{nombre} ===== {Vida_del_Gladiador} =====
        VS
Enemigo ===== {Vida_del_Enemigo} =====\n
Pociones restantes: {Pociones_de_Vida}\n
1- Ataque Pesado
2- Rafaga Veloz
3- Curar\n
¿Que vas a hacer?(1-3): """)
                    if menu.isdigit():
                        menu = int(menu)
                        
                        match menu:
                            case 1:
                                if Vida_del_Enemigo < 20:
                                    Daño_base_Ataque_Pesado = float(Daño_base_Ataque_Pesado)
                                    Daño_base_Ataque_Pesado * 1.5
                                    Vida_del_Enemigo = Vida_del_Enemigo - Daño_base_Ataque_Pesado
                                    print(f"¡Atacaste al enemigo por {Daño_base_Ataque_Pesado} puntos de daño!")
                                    Turno_Gladiador = False
                                else:
                                    Vida_del_Enemigo = Vida_del_Enemigo - Daño_base_Ataque_Pesado
                                    print(f"¡Atacaste al enemigo por {Daño_base_Ataque_Pesado} puntos de daño!")
                                    Turno_Gladiador = False
                            case 2:
                                for i in range(3):
                                    Vida_del_Enemigo = Vida_del_Enemigo - 5
                                    print("> Golpe conectado por 5 de daño")
                                Turno_Gladiador = False
                            case 3:
                                if Pociones_de_Vida > 0:
                                    Vida_del_Gladiador = Vida_del_Gladiador + 30
                                    Pociones_de_Vida = Pociones_de_Vida - 1
                                    Turno_Gladiador = False
                                else:
                                    print("¡No quedan pociones!")
                                    Turno_Gladiador = False
                    else:
                        print("Ingresa solo numeros (1-3)")
            elif Vida_del_Enemigo <= 0:
                Vida_del_Enemigo = 0
                print("""\n {nombre} ===== {Vida_del_Gladiador} =====
        VS
Enemigo == {Vida_del_Enemigo} ==\n""")
                print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
                break
            else:
                Vida_del_Gladiador = 0
                print(f"""\n {nombre} == {Vida_del_Gladiador} ==
        VS
Enemigo ===== {Vida_del_Enemigo} =====\n""")
                print("DERROTA. Has caído en combate.")
                break
    if Vida_del_Enemigo <= 0 or Vida_del_Gladiador <= 0:
        break
    else:
        print("Ingresa solo letras.")