import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("192.168.56.101",5000))

client.sendall(b"HOLAAA")

print("Connected to NetLink server")

input("Press Enter to disconnect...")

client.close()
