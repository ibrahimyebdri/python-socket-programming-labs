import socket
#netstat -ano | findstr :<port>


# --- Choix du port serveur ---
while True:
    try:
        port_serveur = int(input("Port du serveur : "))
        if 1024 <= port_serveur <= 65535:
            break
        else:
            print("Erreur : port entre 1024 et 65535.")
    except ValueError:
        print("Erreur : nombre invalide.")

# --- Création du socket IPv6 ---
sock_client = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)

try:
    sock_client.connect(('::1', port_serveur))
    ip_client, port_client = sock_client.getsockname()[:2]
    print(f"🟢 Connecté depuis [{ip_client}]:{port_client}")

    while True:
        msg = input("💬 Message à envoyer ('fin' ou vide pour quitter) : ")
        sock_client.send(msg.encode('utf-8'))

        if msg.strip().lower() in ['fin', '']:
            print("🔚 Fin du dialogue.")
            break

        reponse = sock_client.recv(1024).decode('utf-8')
        print(f"📨 Réponse du serveur : {reponse}")

except Exception as e:
    print(f"❌ Erreur : {e}")
finally:
    sock_client.close()
    print("🔒 Socket client fermé.")