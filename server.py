import socket
import threading

clients = []
clients_lock = threading.Lock()


def broadcast(message, sender_conn=None):
    """Send a message to every connected client except the sender."""
    with clients_lock:
        for client in clients:
            if client != sender_conn:
                try:
                    client.sendall(message)
                except (ConnectionResetError, BrokenPipeError):
                    clients.remove(client)
                    client.close()


def handle_client(conn, addr):
    """Handle one client: receive messages and broadcast them to everyone else."""
    print(f"New connection from {addr}")
    with clients_lock:
        clients.append(conn)

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print(f"{addr}: {data.decode()}")
            broadcast(data, conn)
    except ConnectionResetError:
        pass
    finally:
        with clients_lock:
            if conn in clients:
                clients.remove(conn)
        conn.close()
        print(f"{addr} disconnected")


server = socket.socket()
server.bind(("localhost", 5000))
server.listen()
print("Waiting for people to connect...")

while True:
    conn, address = server.accept()
    threading.Thread(target=handle_client, args=(conn, address), daemon=True).start()
