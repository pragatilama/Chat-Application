import socket

def start_client():
    host = '127.0.0.1'  # Server IP
    port = 12345        # Same as server

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))

    print("Connected to server. Type 'exit' to quit.")
    
    while True:
        msg = input("You: ")
        client.send(msg.encode())
        if msg.lower() == 'exit':
            break
        reply = client.recv(1024).decode()
        print("Server:", reply)

    client.close()

start_client()
