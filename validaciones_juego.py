
def menu():
    print("Bienvenido al juego de Piedra, Papel o Tijera")
    print("Selecciona una opcion:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
# Funcion para validar la opcion del jugador
def validar_opcion():
    while True:
        try: # Solicitar al jugador que ingrese una opcion
            opcion = int(input("Selecciona una opcion: "))

            # Verificar que el numero este entre 1 y 3
            if opcion >= 1 and opcion <= 3:
                return opcion
            else:
                print("Opcion no valida. Ingresa un numero del 1 al 3.")

        except ValueError: # Capturar el error si el jugador ingresa un valor no numerico
            print("El dato ingresado no es correcto. Debes ingresar un numero.")
            


# Funcion para validar si el jugador desea continuar
def validar_respuesta(respuesta):
    respuesta = respuesta.upper()
    if respuesta == "N":
        return False  # El jugador no desea continuar
    else:
        return True   # El jugador desea continuar


# Funcion para comparar las elecciones
def comparar_elecciones(jugador, computadora):

    if jugador == computadora: 
        return "EMPATE"
 
    elif (jugador == 1 and computadora == 3) or \
         (jugador == 2 and computadora == 1) or \
         (jugador == 3 and computadora == 2):
        puntosJugador = puntosJugador + 1   
        return "GANASTE"

    else:
        puntosComputadora = puntosComputadora + 1
        return "PERDISTE"
def mostrar_eleciones(jugador, computadora):
    opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"} #creo un diccionario para mostrar las elecciones
    print("Tu eleccion:", opciones[jugador])
    print("Eleccion de la computadora:", opciones[computadora])

def resultado_final(puntosJugador, puntosComputadora):
    print("===== FIN DEL JUEGO =====")
    print("Puntuacion final:")
    print("Jugador:", puntosJugador)
    print("Computadora:", puntosComputadora)