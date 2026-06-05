import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
FILE_NAME="weather_data.json"

while True:
    print("1-Continue\n2-Exit")
    choice=int(input("Enter your choice:"))

    if choice==1:
        with open(FILE_NAME,"r",encoding="utf-8") as file:
            new_data=json.load(file)
        
        api_key=os.getenv("API_KEY")

        city=input("Enter the city you want to get weather for:")

        api_url=f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

        result=requests.get(api_url)
        result=result.json()

        if result.get("cod") != 200:
            print("City not found... Try again...")
            continue

        temperature=result["main"]["temp"]
        feels_like=result["main"]["feels_like"]
        humidity=result["main"]["humidity"]
        condition=result["weather"][0]["description"]

        print(f"""
City:{city}
Temperature:{temperature:.2f}
Feels Like:{feels_like:.2f}
Humidity:{humidity:.2f}
Condition:{condition} 
        """)

        data={
            "city":city,
            "temperature":temperature,
            "feels_like":feels_like,
            "humidity":humidity,
            "condition":condition
        }

        new_data.append(data)

        with open(FILE_NAME,"w",encoding="utf-8") as file:
            json.dump(new_data,file,ensure_ascii=False,indent=4)

    elif choice==2:
        print("Exiting...")
        break
    else:
        print("Invalid choice... Try again...")
        continue