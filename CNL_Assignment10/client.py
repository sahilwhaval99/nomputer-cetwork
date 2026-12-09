
import socket

client = socket.socket()
client.connect(("localhost", 5000))

message = input("Enter message: ")
client.send(message.encode())

reply = client.recv(1024).decode()
print("Server:", reply)

client.close()
