import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(URL,timeout=10)
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return {}

def display_weather(data, city):
    if int(data.get("cod",0)) != 200:
        print(f"Error {data.get('message','Unknown Error')}")
        return
    temperature = data.get("main", {}).get("temp","N/A")
    humidity = data.get("main",{}).get("humidity","N/A")
    description = data.get("weather",[{}])[0].get("description","N/A")

    print(f"\nWeather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Description: {description}")

def main():
    while True:
        city = input("Enter a city (or 'quit' to exit): ").lower()
        if city == 'quit':
            print("Goodbye")
            break

        data = get_weather(city)
        display_weather(data,city)

if __name__ == "__main__":
    main()