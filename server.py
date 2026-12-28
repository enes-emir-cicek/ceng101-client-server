import socket

sunucu = socket.socket()
sunucu.bind(("127.0.0.1", 5000))
sunucu.listen()
print("Sunucu 127.0.0.1:5000 adresinde dinliyor...")

while True:
    baglanti, adres = sunucu.accept()
    print("Bağlantı geldi:", adres)

    # Karşılama mesajını gönder ve birinci sayıyı iste
    baglanti.send("Toplama sunucusuna hoş geldiniz!\nLütfen birinci sayıyı girin:".encode())
    sayi1 = int(baglanti.recv(1024).decode())

    # İkinci sayıyı iste
    baglanti.send("Lütfen ikinci sayıyı girin:".encode())
    sayi2 = int(baglanti.recv(1024).decode())

    # Topla ve sonucu gönder
    sonuc = sayi1 + sayi2
    print("Gelen sayılar:", sayi1, "ve", sayi2, "Sonuç:", sonuc)
    baglanti.send(f"Sonuç: {sayi1} + {sayi2} = {sonuc}".encode())

    baglanti.close()
    print("İstemci bağlantısı kapandı.")
