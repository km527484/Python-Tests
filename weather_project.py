import requests

API_KEY = "random"
city = input("Enter city: ")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data.get("main"):
    print(f"Weather in {city}: {data['main']['temp']}°C")
else:
    print("City not found!")



