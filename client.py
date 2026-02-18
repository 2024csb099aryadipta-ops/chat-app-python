import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 12345))

print("Connected to server")

while True:
    message = input("You: ")

    client.send(message.encode())

    reply = client.recv(1024).decode()

    print("Server:", reply)