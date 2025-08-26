import random

print("🎮 Bienvenido al Juego Piedra, Papel o Tijera 🎮")

# Se declara las opciones del juego
opciones = ["piedra", "papel", "tijera"]

def juego_piedra_papel_tijera(jugador1, jugador2):
    if jugador1 not in opciones or jugador2 not in opciones:
        print("⚠️ Opción no válida. Elige entre piedra, papel o tijera.\n")
        return

    if jugador1 == jugador2:
        print(f"Ambos eligieron {jugador1}. Es un empate.\n")
    elif (jugador1 == "piedra" and jugador2 == "tijera") or \
         (jugador1 == "papel" and jugador2 == "piedra") or \
         (jugador1 == "tijera" and jugador2 == "papel"):
        print(f"✅ {jugador1} gana a {jugador2}. ¡Jugador 1 gana!\n")
    else:
        print(f"❌ {jugador2} gana a {jugador1}. ¡Jugador 2 gana!\n")

# Bucle principal del juego
while True:
    print("Elige el modo de juego:")
    print("1. Contra la computadora")
    print("2. Contra otra persona")
    modo = input("Ingresa 1 o 2: ")

    if modo == "1":
        eleccion = input("Jugador 1, elige (piedra, papel, tijera): ").lower()
        computador = random.choice(opciones)
        print(f"La computadora eligió: {computador}")
        juego_piedra_papel_tijera(eleccion, computador)

    elif modo == "2":
        jugador1 = input("Jugador 1, elige (piedra, papel, tijera): ").lower()
        jugador2 = input("Jugador 2, elige (piedra, papel, tijera): ").lower()
        juego_piedra_papel_tijera(jugador1, jugador2)

    else:
        print("⚠️ Modo no válido. Intenta de nuevo.\n")
        continue

    # Preguntar si desea seguir jugando
    seguir = input("¿Quieres jugar otra vez? (s/n): ").lower()
    if seguir != "s":
        print("👋 Gracias por jugar. ¡Hasta pronto!")
        break



    
