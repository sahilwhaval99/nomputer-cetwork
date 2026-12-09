
import socket

server = socket.socket()
server.bind(("localhost", 5000))
server.listen(1)

print("Server is waiting for connection...")

conn, address = server.accept()
print("Client connected")

message = conn.recv(1024).decode()
print("Client:", message)

conn.send("Hello from Server".encode())

conn.close()
server.close()
