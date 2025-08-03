import socket

def start_server():
    host = '127.0.0.1'  # Localhost
    port = 12345        # Any available port

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(1)

    print("Server started. Waiting for client...")
    conn, addr = server.accept()
    print("Connected to:", addr)

    while True:
        msg = conn.recv(1024).decode()
        if msg.lower() == 'exit':
            print("Client disconnected.")
            break
        print("Client:", msg)
        reply = input("You: ")
        conn.send(reply.encode())

    conn.close()
    server.close()

start_server()
