import requests
import matplotlib.pyplot as plt
from config import API_KEY, CITY_NAME, UNIT

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNIT
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.HTTPError:
        print("Invalid City Name or API Key.")
    except requests.exceptions.ConnectionError:
        print("No Internet Connection.")
    except requests.exceptions.Timeout:
        print("Request Timed Out.")
    except requests.exceptions.RequestException as e:
        print("Error:", e)

    return None


def display_weather(data):
    print("\n========== LIVE WEATHER REPORT ==========")
    print(f"City           : {data['name']}")
    print(f"Country        : {data['sys']['country']}")
    print(f"Weather        : {data['weather'][0]['main']}")
    print(f"Description    : {data['weather'][0]['description'].title()}")
    print(f"Temperature    : {data['main']['temp']} °C")
    print(f"Feels Like     : {data['main']['feels_like']} °C")
    print(f"Humidity       : {data['main']['humidity']} %")
    print(f"Pressure       : {data['main']['pressure']} hPa")
    print(f"Wind Speed     : {data['wind']['speed']} m/s")
    print(f"Visibility     : {data['visibility']/1000} km")
    print("=========================================")


def plot_weather(data):
    labels = [
        "Temperature",
        "Humidity",
        "Pressure",
        "Wind Speed"
    ]

    values = [
        data["main"]["temp"],
        data["main"]["humidity"],
        data["main"]["pressure"],
        data["wind"]["speed"]
    ]

    plt.figure(figsize=(9,5))

    bars = plt.bar(labels, values)

    plt.title(f"Weather Dashboard - {data['name']}")
    plt.xlabel("Weather Parameters")
    plt.ylabel("Values")

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2,
            height,
            f"{height:.1f}",
            ha="center"
        )

    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()
    plt.show()


def main():
    weather_data = get_weather(CITY_NAME)

    if weather_data:
        display_weather(weather_data)
        plot_weather(weather_data)


if __name__ == "__main__":
    main()