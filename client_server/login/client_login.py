import getpass
import os
import socket
import sqlite3

import msvcrt

SERVER_IP = "192.168.1.126"  # IP del Raspberry dell'AlphaBot
PORT = 5007

COMANDI = {"w": "w", "a": "a", "s": "s", "d": "d", " ": "x"}


FRECCE = {"H": "+", "P": "-"} 

# Il database si trova nella stessa cartella di questo script
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autenticazione.db")

TENTATIVI_MAX = 3


def verifica_credenziali(username, password):
    """Ritorna True solo se username e password esistono nella tabella centrali."""
    if not os.path.exists(DB_PATH):
        print(f"Errore: database '{DB_PATH}' non trovato.")
        return False

    conn = sqlite3.connect(DB_PATH)
    try:
        riga = conn.execute(
            "SELECT 1 FROM centrali WHERE username = ? AND password = ?",
            (username, password),
        ).fetchone()
        return riga is not None
    finally:
        conn.close()


def autentica():
    """Chiede le credenziali finche' non sono valide o finiscono i tentativi."""
    print("=== Autenticazione AlphaBot ===")
    for tentativo in range(1, TENTATIVI_MAX + 1):
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        if verifica_credenziali(username, password):
            print(f"Accesso consentito: benvenuto {username}!\n")
            return True

        rimasti = TENTATIVI_MAX - tentativo
        print(f"Credenziali errate. Tentativi rimasti: {rimasti}")

    return False


def main():
    if not autentica():
        print("Autenticazione fallita: accesso al robot negato.")
        return

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_IP, PORT))
    print(f"Connesso a {SERVER_IP}:{PORT}")
    print("W/A/S/D = muovi | SPAZIO = stop | SU/GIU = velocita' | Q = esci")

    try:
        while True:
            tasto = msvcrt.getwch().lower()  # legge un tasto senza premere invio

            if tasto in ("\x00", "\xe0"):  # tasto speciale (frecce)
                codice = msvcrt.getwch()
                if codice in FRECCE:
                    client.send(FRECCE[codice].encode())
                    print("Velocita' " + ("aumentata" if codice == "H" else "diminuita"))
                continue

            if tasto == "q":
                client.send(b"q")
                break
            if tasto in COMANDI:
                client.send(COMANDI[tasto].encode())
                print(f"Inviato: {tasto!r}")
    except (KeyboardInterrupt, ConnectionError):
        print("\nConnessione interrotta")
    finally:
        try:
            client.send(b"x")  # ferma il robot prima di uscire
        except OSError:
            pass
        client.close()
        print("Client chiuso")


if __name__ == "__main__":
    main()