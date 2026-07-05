# 🚀 Mini Dirbuster V2 - Multi-Threaded Directory Scanner

Python ile geliştirilmiş, web sunucularındaki gizli dizinleri ve dosyaları tespit etmek amacıyla kullanılan hafif ve güçlü bir dizin tarama (Directory Brute-Forcing) aracıdır. Proje, ilk versiyondaki doğrusal tarama mantığından arındırılarak gerçek siber güvenlik araçlarının mimarisine yükseltilmiştir.

## ✨ Özellikler

* ⚡ **Multi-threading (Çoklu İş Parçacığı):** Eşzamanlı işçiler sayesinde tarama hızını geleneksel yöntemlere göre 10 kata kadar artırır.
* 🔒 **Thread-Safe Mimari:** `threading.Lock` kullanımı sayesinde terminal çıktıları ve dosya yazma işlemleri çakışma (race condition) yaşanmadan temiz bir şekilde gerçekleştirilir.
* 📝 **Otomatik Raporlama:** Bulunan tüm anlamlı HTTP durum kodları (`200 OK`, `301/302 Redirect`, `403 Forbidden`), tarama sonunda otomatik olarak `scan_report.txt` dosyasına kaydedilir.
* 🕵️‍♂️ **Hız Sınırı ve Güvenli Tarama (Stealth Mode):** İş parçacığı sayısı (Thread Count) dinamik olarak ayarlanabilir. Bu sayede hedef sunuculardaki **Rate Limiting (Hız Sınırı)** ve WAF engellemelerine takılmamak için yavaş/gizli taramalar yapılabilir.

## 🛠️ Kurulum ve Gereksinimler

Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz.

1. Depoyu klonlayın:
```bash
git clone https://github.com/M3ryem/mini-dirbuster.git
cd mini-dirbuster
```

2. Gerekli kütüphaneleri yükleyin:
```bash
python -m pip install -r requirements.txt
```

## 🚀 Kullanım

Aracı başlatmak için terminalde şu komutu çalıştırmanız yeterlidir:

```bash
python dirbuster.py
```

Tarama esnasında araç sizden şu bilgileri isteyecektir:
* **Hedef URL:** Taramak istediğiniz web sitesi (örn: `https://httpbin.org`)
* **Wordlist Yolu:** Tarama için kullanılacak kelime listesi (Boş bırakılırsa varsayılan olarak dizindeki `wordlist.txt` seçilir)
* **Thread Sayısı:** Aynı anda kaç iş parçacığının çalışacağı (Sunucu korumalarından kaçınmak için `1` ila `10` arasında dengeli bir değer seçilmesi önerilir)

## ⚖️ Yasal Uyarı (Disclaimer)

Bu araç tamamen **eğitim ve siber güvenlik farkındalığı** amacıyla geliştirilmiştir. Yasal izinleri alınmamış hedef sistemler üzerinde tarama yapmak suç teşkil edebilir. Bu aracın kullanımından doğabilecek yasal sorumluluklar tamamen son kullanıcıya aittir.
