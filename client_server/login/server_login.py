import socket
import time

from AlphaBot import AlphaBot  
HOST = "0.0.0.0"   # ascolta su tutte le interfacce
PORT = 5007
BUFSIZE = 1024

VEL_MIN = 10
VEL_MAX = 100
VEL_STEP = 10

velocita = 50  # velocita' iniziale (0-100)

bot = AlphaBot()
bot.stop()


def imposta_velocita(v):
    """Imposta la velocita' (duty cycle PWM) su entrambi i motori."""
    global velocita
    velocita = max(VEL_MIN, min(VEL_MAX, v))
    bot.setPWMA(velocita)
    bot.setPWMB(velocita)
    print(f"[SERVER] Velocita': {velocita}")


imposta_velocita(velocita)


def esegui(comando):
    """Esegue il comando ricevuto. Ritorna False se bisogna chiudere."""
    if comando == "+":
        imposta_velocita(velocita + VEL_STEP)
    elif comando == "-":
        imposta_velocita(velocita - VEL_STEP)
    elif comando == "w":
        bot.forward()
    elif comando == "s":
        bot.backward()
    elif comando == "a":
        bot.left()
    elif comando == "d":
        bot.right()
    elif comando == "x":
        bot.stop()
    elif comando == "q":
        bot.stop()
        return False
    return True


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"[SERVER] In ascolto sulla porta {PORT}...")

    try:
        while True:
            conn, addr = server.accept()
            print(f"[SERVER] Client connesso: {addr}")
            try:
                attivo = True
                while attivo:
                    data = conn.recv(BUFSIZE)
                    if not data:  # il client ha chiuso
                        break
                    # il client puo' inviare piu' caratteri insieme
                    for c in data.decode(errors="ignore").lower():
                        print(f"[SERVER] Comando: {c}")
                        if not esegui(c):
                            attivo = False
                            break
            except ConnectionResetError:
                print("[SERVER] Connessione persa")
            finally:
                bot.stop()  # sicurezza: il robot non deve restare in movimento
                conn.close()
                print("[SERVER] Client disconnesso")
    except KeyboardInterrupt:
        print("\n[SERVER] Chiusura")
    finally:
        bot.stop()
        server.close()


if __name__ == "__main__":
    main()