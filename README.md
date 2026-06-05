🌤️ Weather CLI App

Basit ama işlevsel bir Python komut satırı hava durumu uygulaması. OpenWeather API kullanarak anlık hava durumu bilgilerini çeker ve geçmiş verileri JSON dosyasına kaydeder.

🚀 Özellikler
🌍 Şehir bazlı hava durumu sorgulama
🌡️ Anlık sıcaklık (Celsius)
🤖 Hissedilen sıcaklık bilgisi
💧 Nem oranı
🌤️ Hava durumu açıklaması (Türkçeye çevrilmiş)
💾 Arama geçmişini JSON dosyasına kaydetme
🔁 Sürekli çalışan CLI menü sistemi
🧠 Kullanılan Teknolojiler

Python 3
Requests kütüphanesi
OpenWeather API
JSON veri yönetimi

📦 Kurulum

1. Projeyi indir
git clone https://github.com/kullanici-adin/weather-cli-app.git
cd weather-cli-app
2. Gerekli kütüphaneleri yükle
pip install -r requirements.txt

🔑 API Anahtarı

Bu projeyi kullanmak için OpenWeather API anahtarı gereklidir.

👉 Ücretsiz almak için:
https://openweathermap.org/api

config.py dosyasına ekle:
API_KEY = "SENIN_API_KEYIN"

▶️ Çalıştırma

python main.py

🖥️ Kullanım

Program çalıştırıldıktan sonra:

1-Devam
2-Cikis
Secimini yap:
1 seçeneği:
Şehir istenir
Hava durumu çekilir
Ekrana yazdırılır
JSON dosyasına kaydedilir
2 seçeneği:
Program sonlanır


📊 Örnek Çıktı

Sehir: Istanbul
Sicaklik: 25.30°C
Hissedilen: 26.10°C
Nem: %60
Durum: Açık hava

⚠️ Notlar

İnternet bağlantısı gereklidir
OpenWeather API limitlerine dikkat edilmelidir