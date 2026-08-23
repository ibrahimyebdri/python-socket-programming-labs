""" import socket

#exo 2 part1 
# netstat -an 
# netstat -an | findstr "60000" si ya time_wait c temps du windows dattendre en cas y a paquets perdus avant de se fermer le socket


#  IPv4 et TCP
sock_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket client créé.")


try:
    sock_client.connect(('127.0.0.1', 60000))
    print("Connecté au serveur sur le port 60000.")


    message_a_envoyer = "Hello server de ibrahim je suis le client !"
    sock_client.send(message_a_envoyer.encode('utf-8'))
    print("Message envoyé au serveur.")

    # On attend la réponse du serveur
    msg_serveur_bytes = sock_client.recv(1024)
    msg_serveur = msg_serveur_bytes.decode('utf-8')
    print(f"Message reçu du serveur : '{msg_serveur}'")

except ConnectionRefusedError:
    print("La connexion a été refusée.")

finally:
    # --- 5. Fermeture du socket ---
    # Quoi qu'il arrive, on ferme le socket à la fin.
    sock_client.close()
    print("Socket client fermé.") """











#exo 2 part 2 dynamique saisie port
import socket

port_serveur = int(input("Port du serveur : "))
message = input("Message à envoyer : ")

sock_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Autoriser la réutilisation du port
sock_client.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    sock_client.bind(('0.0.0.0', 62000))    #oblig le port sinon qst dernier doit la supprimer
    sock_client.connect(('127.0.0.1', port_serveur))
    print("✅ Connecté au serveur.")

    print(f"📤 Envoi du message : '{message}'")
    sock_client.send(message.encode('utf-8'))

    reponse = sock_client.recv(1024).decode('utf-8')
    print(f"📨 Réponse du serveur : '{reponse}'")

except Exception as e:
    print(f"❌ Erreur : {e}")
finally:
    sock_client.close()
    print("🔒 Socket client fermé.")