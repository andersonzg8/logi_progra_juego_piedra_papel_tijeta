Algoritmo Piedra_Papel_Tijera
	Definir jugador, computadora Como Entero
	Definir respuesta Como Cadena
	Definir puntosJugador, puntosComputadora Como Entero
	puntosJugador <- 0
	puntosComputadora <- 0
	Repetir
		Escribir '===== PIEDRA, PAPEL O TIJERA ====='
		Escribir '1. Piedra'
		Escribir '2. Papel'
		Escribir '3. Tijera'
		Escribir 'Selecciona una opcion:'
		Leer jugador
		Si jugador>=1 Y jugador<=3 Entonces
			computadora <- Aleatorio(1,3)
			Escribir 'Tu eleccion: ', jugador
			Escribir 'Eleccion de la computadora: ', computadora
			Si jugador=computadora Entonces
				Escribir 'Resultado: EMPATE'
			SiNo
				Si (jugador=1 Y computadora=3) O (jugador=2 Y computadora=1) O (jugador=3 Y computadora=2) Entonces
					Escribir 'Resultado: GANASTE'
					puntosJugador <- puntosJugador+1
				SiNo
					Escribir 'Resultado: PERDISTE'
					puntosComputadora <- puntosComputadora+1
				FinSi
			FinSi
			Escribir 'Puntos del jugador: ', puntosJugador
			Escribir 'Puntos de la computadora: ', puntosComputadora
		SiNo
			Escribir 'Opcion no valida. Intenta nuevamente.'
		FinSi
		Escribir 'Deseas jugar otra vez? (S/N)'
		Leer respuesta
		respuesta <- Mayusculas(respuesta)
	Hasta Que respuesta='N'
	Escribir '===== FIN DEL JUEGO ====='
	Escribir 'Puntuacion final:'
	Escribir 'Jugador: ', puntosJugador
	Escribir 'Computadora: ', puntosComputadora
FinAlgoritmo
