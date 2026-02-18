import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 12345))
server.listen()

print("Server started. Waiting for connection...")

conn, addr = server.accept()

print("Client connected:", addr)

while True:
    message = conn.recv(1024).decode()

    if not message:
        break

    print("Client:", message)

    reply = input("You: ")

    conn.send(reply.encode())