# server_udp.py
import socket

HOST = '0.0.0.0'
PORT = 60000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
print(f"Serveur UDP en écoute sur {HOST}:{PORT}")

try:
    while True:
        data, addr = sock.recvfrom(4096)
        print(f"Reçu de {addr}: {data.decode()}")
        # Echo de réponse
        sock.sendto(b"msg: " + data, addr)
except KeyboardInterrupt:
    print("Arrêt serveur")
finally:
    sock.close()
