import socket
port = 1234
address ='127.0.0.1'
BUF_SIZE = 1024

#CREATE SOCKET OBJECT NAME "CON"
con =socket.socket(socket.AF_INET,socket.SOCK_STREAM)
con.connect((address,port))

message =input("Tyep Here :")
con.send(bytes(message,"utf-8")) 

data =con.recv(BUF_SIZE)
con.close()
print(data.decode("utf-8"))
