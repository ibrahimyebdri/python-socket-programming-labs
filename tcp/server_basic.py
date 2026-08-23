""" 
import socket

# socket.AF_INET : IPv4
# socket.SOCK_STREAM : TCP 

sock_serv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket serveur créé.")


sock_serv.bind(('127.0.0.1', 60000))
print("Socket lié à l'adresse 127.0.0.1 et au port 60000.")

sock_serv.listen(1)
print("Le serveur est en mode écoute...")


sock_client, adr_client = sock_serv.accept()
print(f"Client connecté avec l'adresse {adr_client}")


msg_client_bytes = sock_client.recv(1024)

msg_client = msg_client_bytes.decode('utf-8')
print(f"Message reçu du client : '{msg_client}'")


message_bienvenue = "Welcome to this server"


sock_client.send(message_bienvenue.encode('utf-8'))
print("Message de bienvenue envoyé au client.")


sock_client.close()
print("Connexion avec le client fermée.")


sock_serv.close()
print("Socket serveur fermé.")

 """












## exo 2 part 2 dynamique saisie port
import socket

# --- Saisie dynamique du port du serveur ---
while True:
    try:
        port_serveur = int(input("Veuillez saisir le port du serveur : "))
        if 1024 <= port_serveur <= 65535:
            break
        else:
            print("Erreur : Le port doit être entre 1024 et 65535.")
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide.")

# --- Création du socket serveur ---
sock_serv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("✅ Socket serveur créé.")

try:
    sock_serv.bind(('127.0.0.1', port_serveur))
    print(f"🔗 Socket lié à 127.0.0.1:{port_serveur}")

    sock_serv.listen(5)
    print("📡 Le serveur est en écoute...")

    while True:
        print("\n🕓 En attente d'une nouvelle connexion...")
        sock_client, adr_client = sock_serv.accept()
        print(f"👤 Client connecté depuis {adr_client[0]}:{adr_client[1]}")

        try:
            msg_client_bytes = sock_client.recv(1024)
            msg_client = msg_client_bytes.decode('utf-8')
            print(f"📨 Message reçu : '{msg_client}'")

            message_bienvenue = "✅ Message bien reçu par le serveur !"
            sock_client.send(message_bienvenue.encode('utf-8'))
            print("📤 Message de confirmation envoyé.")

        except Exception as e:
            print(f"❌ Erreur lors de la communication avec le client : {e}")

        finally:
            sock_client.close()
            print("🔒 Connexion client fermée.")

except Exception as e:
    print(f"❌ Erreur serveur : {e}")

finally:
    sock_serv.close()
    print("🛑 Serveur arrêté.")