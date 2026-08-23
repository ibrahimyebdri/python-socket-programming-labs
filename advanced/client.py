
import socket           # Pour créer et utiliser les sockets réseau
import threading        # Pour gérer un thread parallèle (réception)
from tkinter import *   # Pour construire l’interface graphique (Tkinter)


# -------------------------------
# Fonction de réception des messages UDP
# -------------------------------
def start_receive(sock, text_widget, stop_event):
    # Boucle tant que l'événement d'arrêt n’est pas activé
    while not stop_event.is_set():
        try:
            # recvfrom : attend un message UDP (bloquant)
            data, addr = sock.recvfrom(2048)
            # Active temporairement la zone texte pour y écrire
            text_widget.configure(state='normal')
            # Affiche le message reçu avec l’adresse source
            text_widget.insert(END, f"From {addr}: {data.decode(errors='replace')}\n")
            text_widget.see(END)  # Fait défiler vers le bas automatiquement
            text_widget.configure(state='disabled')
        except OSError:
            # Arrive quand le socket est fermé → on sort
            break
        except Exception as e:
            # En cas d’erreur, on l’affiche dans la zone texte
            text_widget.configure(state='normal')
            text_widget.insert(END, f"[Erreur réception] {e}\n")
            text_widget.configure(state='disabled')
            break


# -------------------------------
# Fonction de connexion au serveur UDP
# -------------------------------
def connect():
    global client_sock, recv_thread, stop_event
    ip = entry_ip.get().strip()  # Récupère l’adresse IP entrée par l’utilisateur
    try:
        # Convertit le port en entier
        port = int(entry_port.get().strip())
    except ValueError:
        # Si la conversion échoue → message d’erreur
        append("Port invalide")
        return
    try:
        # Création du socket UDP
        client_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # Liaison à n’importe quel port local (port = 0 → choisi automatiquement)
        client_sock.bind(('', 0))
    except Exception as e:
        append(f"Erreur socket: {e}")
        return

    # Enregistre l’adresse IP et le port du serveur pour les prochains envois
    server_addr[:] = [ip, port]

    # Réinitialise l’événement d’arrêt
    stop_event.clear()

    # Crée et démarre le thread de réception (fonction start_receive)
    recv_thread = threading.Thread(
        target=start_receive,
        args=(client_sock, text_area, stop_event),
        daemon=True
    )
    recv_thread.start()

    # Active/désactive les boutons selon l’état de la connexion
    btn_send.config(state=NORMAL)
    btn_connect.config(state=DISABLED)
    btn_disconnect.config(state=NORMAL)

    # Affiche une confirmation dans la zone texte
    append(f"Ready -> {ip}:{port}")


# -------------------------------
# Fonction d’envoi de message
# -------------------------------
def send():
    if not client_sock:
        append("Non connecté")
        return
    msg = entry_msg.get()  # Récupère le texte à envoyer
    if not msg:
        return
    try:
        # Envoie le message au serveur UDP défini
        client_sock.sendto(msg.encode(), tuple(server_addr))
        append(f"Sent: {msg}")  # Affiche dans la zone texte
        entry_msg.delete(0, END)  # Vide le champ de saisie
    except Exception as e:
        append(f"Erreur envoi: {e}")


# -------------------------------
# Fonction de déconnexion
# -------------------------------
def disconnect():
    global client_sock
    # Demande l’arrêt du thread de réception
    stop_event.set()
    try:
        if client_sock:
            # Ferme le socket proprement
            client_sock.close()
    except:
        pass
    client_sock = None
    # Met à jour les boutons (désactive "Send", réactive "Connect")
    btn_send.config(state=DISABLED)
    btn_connect.config(state=NORMAL)
    btn_disconnect.config(state=DISABLED)
    append("Déconnecté")


# -------------------------------
# Fonction utilitaire : affiche du texte dans la zone
# -------------------------------
def append(s):
    text_area.configure(state='normal')
    text_area.insert(END, s + "\n")
    text_area.see(END)
    text_area.configure(state='disabled')


# ==============================
# Interface graphique Tkinter 
# ==============================
root = Tk()                      # Crée la fenêtre principale
root.title("Simple UDP Client")  # Titre de la fenêtre

# Ligne 1 : IP + Port + Bouton Connect
Label(root, text="IP:").grid(row=0, column=0, padx=4, pady=4)
entry_ip = Entry(root)
entry_ip.grid(row=0, column=1, padx=4)
entry_ip.insert(0, "127.0.0.1")  # IP par défaut = localhost

Label(root, text="Port:").grid(row=0, column=2, padx=4)
entry_port = Entry(root, width=6)
entry_port.grid(row=0, column=3, padx=4)
entry_port.insert(0, "60000")    # Port par défaut

btn_connect = Button(root, text="Connect", command=connect)
btn_connect.grid(row=0, column=4, padx=4)

# Ligne 2 : Zone de texte principale
text_area = Text(root, width=60, height=20, state='disabled')
text_area.grid(row=1, column=0, columnspan=5, padx=6, pady=6)

# Ligne 3 : Champ message + bouton Send
entry_msg = Entry(root, width=50)
entry_msg.grid(row=2, column=0, columnspan=4, padx=6, pady=6)

btn_send = Button(root, text="Send", command=send, state=DISABLED)
btn_send.grid(row=2, column=4, padx=4)

# Ligne 4 : Bouton Disconnect
btn_disconnect = Button(root, text="Disconnect", command=disconnect, state=DISABLED)
btn_disconnect.grid(row=3, column=4, pady=4)


# -------------------------------
# Variables globales
# -------------------------------
client_sock = None       # Socket UDP (sera créé à la connexion)
recv_thread = None       # Thread de réception
server_addr = ["", 0]    # Contient l’IP et le port du serveur

import threading as _t
stop_event = _t.Event()  # Sert à arrêter proprement le thread de réception


# -------------------------------
# Fermeture propre de la fenêtre
# -------------------------------
def on_close():
    disconnect()   # Ferme le socket si nécessaire
    root.destroy() # Ferme la fenêtre

# On intercepte la fermeture pour bien nettoyer les ressources
root.protocol("WM_DELETE_WINDOW", on_close)

# Lance la boucle principale Tkinter (interface réactive)
root.mainloop()
