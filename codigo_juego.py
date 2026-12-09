
import random #libreria para generar numeros aleatorios

# Definir variables
jugador = 0
computadora = 0
respuesta = "" #esta variable se usara para preguntar si el jugador desea continuar jugando

# Inicializar puntuaciones
puntosJugador = 0
puntosComputadora = 0

# Bucle principal del juego
while True: 

    print("===== PIEDRA, PAPEL O TIJERA =====") 
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    print("Selecciona una opcion:")
    jugador = int(input()) #ingresar la opcion del jugador por teclado

    # Validar la opcion del jugador solo debe estar entre 1 y 3
    if jugador >= 1 and jugador <= 3:

        # La computadora elige aleatoriamente
        #invoco la libreria random. randint() para generar un numero aleatorio (desde,hasta)
        computadora = random.randint(1, 3) #genera un numero aleatorio entre 1 y 3
        #imprimo las elecciones del jugador y de la computadora
        print("Tu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)

        # Comparar las elecciones
        if jugador == computadora:
            print("Resultado: EMPATE")

        elif (jugador == 1 and computadora == 3) or \
             (jugador == 2 and computadora == 1) or \
             (jugador == 3 and computadora == 2):

            print("Resultado: GANASTE")
            puntosJugador = puntosJugador + 1

        else: #cualquier otra combinacion significa que la computadora gano
            print("Resultado: PERDISTE")
            puntosComputadora = puntosComputadora + 1

        # Mostrar puntuaciones
        print("Puntos del jugador:", puntosJugador)
        print("Puntos de la computadora:", puntosComputadora)

    else:
        print("Opcion no valida. Intenta nuevamente.")

    # Preguntar si desea continuar
    print("-----------------Deseas jugar otra vez?------------------- ")
    respuesta = input("Ingrese cualquier tecla para seguir jugando o 'N' para salir: ")
    respuesta = respuesta.upper() #usar upper() para convertir la respuesta a mayusculas
    print("Respuesta:", respuesta)
    if respuesta == "N": 
        break

# Mostrar resultados finales
print("===== FIN DEL JUEGO =====")
print("Puntuacion final:")
print("Jugador:", puntosJugador)
print("Computadora:", puntosComputadora)
