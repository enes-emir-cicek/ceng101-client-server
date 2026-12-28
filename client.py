import socket

istemci = socket.socket()
istemci.connect(("127.0.0.1", 5000))
print("Sunucuya bağlanıldı.")

# Karşılama mesajı ve birinci sayı
print(istemci.recv(1024).decode())
sayi1 = input("> ")
istemci.send(sayi1.encode())

# İkinci sayı
print(istemci.recv(1024).decode())
sayi2 = input("> ")
istemci.send(sayi2.encode())

# Sonuç
print(istemci.recv(1024).decode())

istemci.close()
print("Bağlantı kapatıldı.")
