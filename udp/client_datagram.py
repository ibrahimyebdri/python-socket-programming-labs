import socket
import sys
import os

def clear_screen():
    """Efface l'écran de la console """
    command = 'cls' 
    os.system(command)

IP_SERVEUR = "127.0.0.1"
BUFFER_SIZE = 1024
TIMEOUT_SECONDES = 5 # Temps d'attente max pour une réponse


clear_screen()
print("--- Lancement du Client UDP ---")

message_a_envoyer = "Bonjour serveur (message statique)"
port_serveur = 12345 
client_socket = None 
try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.settimeout(TIMEOUT_SECONDES) # Définir le timeout

    print(f"Envoi du message '{message_a_envoyer}' à {IP_SERVEUR}:{port_serveur}...")
    client_socket.sendto(message_a_envoyer.encode(), (IP_SERVEUR, port_serveur))

    print("En attente d'une réponse du serveur...")
    reponse, adresse_serveur = client_socket.recvfrom(BUFFER_SIZE)
    print(f"✅ Réponse reçue de {adresse_serveur} : {reponse.decode()}")

# --- Gestion des exceptions ---
except socket.timeout:
    print(f"\n ERREUR : Timeout dépassé ({TIMEOUT_SECONDES}s). Le serveur n'a pas répondu.")
    sys.exit(1)

except OSError as e:
    print(f"\n ERREUR RÉSEAU : Impossible de communiquer avec le serveur. {e}")
    sys.exit(1)

finally:
    if client_socket:
        client_socket.close()
        print("Socket client fermée.")