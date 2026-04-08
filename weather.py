import requests

def get_weather_wttr(location='Diemen'):
    url = f'https://wttr.in/{location}?format=j1'
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        current = data['current_condition'][0]
        print(f"🌦️ Weather in {location}:")
        print(f"Temperature: {current['temp_C']}°C")
        print(f"Condition: {current['weatherDesc'][0]['value']}")
        print(f"Humidity: {current['humidity']}%")
        print(f"Wind Speed: {current['windspeedKmph']} km/h")
    else:
        print("Error: Could not get weather data.")

get_weather_wttr('Madrid')
