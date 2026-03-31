usuario = "alumno"
clave = "python123"
intento = 3
while intento != 0:
    print("\n=======Logueo Campus UTN=======\n")
    logueo_usuario = input("Ingresa tu nombre de usuario: ")
    logueo_clave = input("Ingresa tu clave: ")
    if logueo_usuario == usuario and logueo_clave == clave:
        print("Acceso concedido")
        while True:
            menu = input("""\n====== Menu Campus UTN ======\n
1- Ver estado de inscripcion
2- Cambiar Clave
3- Mostrar mensaje motivacional
4- Salir

Ingresa una opcion 1-4: """)
            if menu.isdigit():
                menu = int(menu)
                if menu == 1:
                    print("\nInscripto")
                elif menu == 2:
                    nueva_contraseña = input("\nEscribe la nueva contraseña: ")
                    confirmacion_contraseña = input("Confirma la nueva contraseña: ")
                    if confirmacion_contraseña == nueva_contraseña and len(nueva_contraseña) >= 6 :
                        print("\nContraseña cambiada correctamente")
                    elif len(nueva_contraseña) < 6:
                        print("La contraseña debe tener 6 o mas caracteres")
                    else:
                        print("Error en la confirmacion de la nueva contraseña")
                elif menu == 3:
                    print("\n“Si crees en ti mismo ya has ganado.” ")
                elif menu == 4:
                    print("\nAdios\n")
                    break
                else:
                    print("\nERROR")
            else:
                print("ERROR")
        break
    elif logueo_usuario != usuario or logueo_clave != clave:
        print(f"\nUsuario o contraseña incorrecta, intentos restantes {intento - 1}")
        intento -= 1
if intento == 0:
    print("⛔Cuenta bloqueada⛔\n")