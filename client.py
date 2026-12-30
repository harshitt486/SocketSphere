import socket
import threading

def receive(sock):
    while True:
        data = sock.recv(1024)
        if not data:
            print("Other person left. Press Ctrl+C to exit.")
            break
        print("Friend:", data.decode())

client = socket.socket()
client.connect(("localhost", 5000))
print("Connected! Type and press Enter.")

threading.Thread(target=receive, args=(client,), daemon=True).start()
while True:
    client.sendall(input().encode())