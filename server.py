import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("192.168.56.101",5000))

server.listen(5)

connection,address = server.accept()

print ("Client connecte : " , address)
data = connection.recv(1024)
print("Received:",data)
input("Appuyez sur Entree pour terminer...")

