#1
import requests
from datetime import datetime

API_KEY = "5b96474c03a728299b1213a3153b16f0"
CITY = "Moscow"

def get_weather(city_name, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric&lang=ru"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            temperature = data['main']['temp']
            humidity = data['main']['humidity']
            pressure = data['main']['pressure']
            
            print(f"\nПогода в городе: {city_name}")
            print(f"температура: {temperature:.1f}°C")
            print(f"влажность: {humidity}%")
            print(f"давление: {pressure} гПа")
            
        elif response.status_code == 404:
            print(f"Город '{city_name}' не найден")
        else:
            print(f"Ошибка: {response.status_code}")
            
    except Exception as e:
        print(f"Ошибка: {e}")

get_weather(CITY, API_KEY)

#2
print("-" * 30)
url = "http://api.open-notify.org/astros.json"
response = requests.get(url)
data = response.json()

print(f"Всего в космосе: {data['number']}")

for person in data['people'][:7]:
    print(f"имя: {person['name']}")
    print(f"корабль: {person['craft']}")