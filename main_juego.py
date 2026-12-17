
import random  # Libreria para generar numeros aleatorios

# Importar funciones desde validaciones_juego.py
from validaciones_juego import menu, validar_opcion, validar_respuesta, comparar_elecciones, mostrar_eleciones, resultado_final

# Inicializar variables 
puntosJugador = 0
puntosComputadora = 0
# Bucle principal del juego
while True:
    # Mostrar el menu
    menu() #invoco la funcion menu() para mostrar el menu del juego
    # Validar la opcion del jugador
    jugador = validar_opcion() #invoco la funcion validar_opcion() para validar la opcion del jugador
    # La computadora elige aleatoriamente un numero entre 1 y 3
    computadora = random.randint(1, 3)
    # Mostrar las elecciones
    mostrar_eleciones(jugador, computadora)
    # Comparar las elecciones
    resultado = comparar_elecciones(jugador, computadora)
    print("Resultado:", resultado)
    # Actualizar las puntuaciones
    if resultado == "GANASTE":
        puntosJugador += 1
    elif resultado == "PERDISTE":
        puntosComputadora += 1 
    # Mostrar puntuaciones
    print("Puntos del jugador:", puntosJugador)
    print("Puntos de la computadora:", puntosComputadora)
    # Preguntar si desea continuar
    print("-----------------Deseas jugar otra vez?-------------------")
    respuesta = input("Ingrese cualquier tecla para seguir jugando o 'N' para salir: ")
    # Validar la respuesta
    continuar = validar_respuesta(respuesta)
    print("Respuesta:", respuesta.upper())
    if continuar == False:
        break  # Salir del bucle si el jugador no desea continuar   
# Mostrar el resultado final del juego
resultado_final(puntosJugador, puntosComputadora)
