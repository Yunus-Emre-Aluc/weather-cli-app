import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
FILE_NAME="weather_data.json"

weather_translate={
    "clear sky":"Açik hava",
    "few clouds":"Az bulutlu",
    "scattered clouds":"Parçali bulutlu",
    "broken clouds":"Çok bulutlu",
    "shower rain":"Sağanak yağiş",
    "rain":"Yağmurlu",
    "thunderstorm":"Gök gürültülü firtina",
    "snow":"Karli",
    "mist":"Sisli"
}

while True:
    print("1-Devam\n2-Cikis")
    secim=int(input("Secimini yap:"))

    if secim==1:
        with open(FILE_NAME,"r",encoding="utf-8") as file:
            new_data=json.load(file)
        
        api_key=os.getenv("API_KEY")

        ogrenmek_istedigin_sehir=input("Hava durumunu ogrenmek istedigin sehir:")

        api_url=f'http://api.openweathermap.org/data/2.5/weather?q={ogrenmek_istedigin_sehir}&appid={api_key}&units=metric'

        result=requests.get(api_url)
        result=result.json()

        if result.get("cod") != 200:
            print("Sehir bulunamadi...Tekrar dene...")
            continue

        sicaklik=result["main"]["temp"]
        hissedilen=result["main"]["feels_like"]
        nem=result["main"]["humidity"]

        raw_durum=result["weather"][0]["description"]
        durum=weather_translate.get(raw_durum,raw_durum)

        print(f"""
Sehir:{ogrenmek_istedigin_sehir}
Sicaklik:{sicaklik:.2f}
Hissedilen:{hissedilen:.2f}
Nem:{nem:.2f}
Durum:{durum} 
        """)

        data={
            "city":ogrenmek_istedigin_sehir,
            "sicaklik":sicaklik,
            "hissedilen":hissedilen,
            "nem":nem,
            "durum":durum
        }

        new_data.append(data)

        with open(FILE_NAME,"w",encoding="utf-8") as file:
            json.dump(new_data,file,ensure_ascii=False,indent=4)

    elif secim==2:
        print("Cikis yapiliyor...")
        break
    else:
        print("Yanlis tercih yaptiniz...Tekrar dene...")
        continue