# CENG101 – İstemci–Sunucu ile Toplama Uygulaması

**Ad Soyad:** Enes Emir Çiçek
**Öğrenci No:** 250444034

Python `socket` kütüphanesiyle yazılmış, tek thread çalışan bir toplama sunucusu ve ona bağlanan bir istemci. Sayıları istemci gönderir, toplamayı sunucu yapar. Program tam sayılarla çalışır.

## Nasıl çalıştırılır?

Python 3 yeterlidir, ek kütüphane gerekmez. Bu klasörde iki ayrı terminal açın.

1. terminal (önce sunucu):

```
python server.py
```

2. terminal:

```
python client.py
```

Sunucu, bir istemcinin işi bitince yenisini bekler. Durdurmak için sunucu terminalini kapatın.

## Video

demo.mp4

## Sorular

### Sunucu tarafında `bind`, `listen` ve `accept` ne işe yarar?

bind: sunucunun adresini ve portunu belirliyor.
listen: sunucu bağlantı beklemeye başlıyor.
accept: gelen istemciyi kabul ediyor.Kimse yoksa bekler: sunucuyu açınca dinliyor... yazıp durması buydu. İstemciyi çalıştırdığın an Bağlantı geldi: ... yazdı, çünkü accept onu içeri aldı.

### İstemci, sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?

İstemci bağlanamaz çünkü sunucu açık değil hata verir.

### Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?

Denediğim zaman ilk istemcinin çalıştığını ve cevap beklediğini gördüm. İkinci istemciyi çalıştırdığımda "Sunucuya bağlanıldı" yazdı ama ilk istemcinin işlemi bitmeden karşılama mesajı gelmedi bekledi.
