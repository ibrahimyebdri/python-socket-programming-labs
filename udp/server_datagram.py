import socket
import sys
import os
import platform 

def clear_screen():
    """Efface l'écran de la console en fonction de l'OS."""
    command = 'cls'
    os.system(command)

IP_SERVEUR = "127.0.0.1"
PORT_SERVEUR = 12345 
BUFFER_SIZE = 1024

clear_screen()
print("--- Lancement du Serveur UDP ---")

serveur_socket = None # Initialisation
try:
    serveur_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    print(f"Tentative de liaison sur {IP_SERVEUR}:{PORT_SERVEUR}...")
    serveur_socket.bind((IP_SERVEUR, PORT_SERVEUR))
    print(f" Serveur en écoute sur {IP_SERVEUR}:{PORT_SERVEUR}")
    print("Appuyez sur Ctrl+C pour arrêter le serveur.")

    # 3. Boucle principale d'écoute
    while True:
        message, adresse_client = serveur_socket.recvfrom(BUFFER_SIZE)
        print(f"\nMessage reçu de {adresse_client} : {message.decode()}")
        reponse = "Message bien reçu par le serveur !"
        serveur_socket.sendto(reponse.encode(), adresse_client)
        print(f"Réponse envoyée à {adresse_client}")

# --- Gestion des exceptions ---
except OSError as e:
    # Erreur si le port est déjà utilisé ou si l'adresse IP est invalide
    print(f"\n ERREUR DE LIAISON : {e}")
    print("Le port est peut-être déjà utilisé ou l'adresse IP est incorrecte.")
    sys.exit(1) # Quitter avec un code d'erreur

except KeyboardInterrupt:
    # L'utilisateur a pressé Ctrl+C
    print("\n Arrêt du serveur demandé par l'utilisateur.")
    sys.exit(0) # Quitter proprement

finally:
    if serveur_socket:
        serveur_socket.close()
        print("Socket serveur fermée.")