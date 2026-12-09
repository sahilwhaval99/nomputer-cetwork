
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("localhost", 5000))

print("UDP Server is waiting...")

message, address = server.recvfrom(1024)

print("Client:", message.decode())

server.sendto("Hello from UDP Server".encode(), address)

server.close()
