import socket
#netstat -ano | findstr :62000

# --- Choix du port ---
while True:
    try:
        port_serveur = int(input("Port du serveur : "))
        if 1024 <= port_serveur <= 65535:
            break
        else:
            print("Erreur : port entre 1024 et 65535.") 
    except ValueError:
        print("Erreur : nombre invalide.")

# --- Création du socket IPv6 inet6 --- 
sock_serv = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
sock_serv.bind(('::1', port_serveur))  # ::1 = localhost IPv6
sock_serv.listen(5)
print(f"🟢 Serveur IPv6 en écoute sur [::1]:{port_serveur}")

while True:
    sock_client, adr_client = sock_serv.accept()
    print(f"\n👤 Client connecté depuis {adr_client[0]}:{adr_client[1]}")

    try:
        while True:
            msg = sock_client.recv(1024).decode('utf-8')
            print(f"📨 Reçu : '{msg}'")

            if msg.strip().lower() in ['fin', '']:
                print("🔚 Fin du dialogue avec ce client.")
                break

            reponse = f"✅ Message reçu : '{msg}'"
            sock_client.send(reponse.encode('utf-8'))
    except Exception as e:
        print(f"❌ Erreur client : {e}")
    finally:
        sock_client.close()
        print("🔒 Connexion client fermée.")