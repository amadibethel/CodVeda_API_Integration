import requests


def get_weather(city):
    try:
        # Step 1: Convert city to coordinates using Open-Meteo Geocoding API
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_response = requests.get(geo_url, timeout=10)
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("City not found. Please try again.")
            return

        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]
        location_name = geo_data["results"][0]["name"]

        # Step 2: Fetch weather data
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={latitude}&longitude={longitude}&current_weather=true"
        )

        weather_response = requests.get(weather_url, timeout=10)
        weather_response.raise_for_status()

        weather_data = weather_response.json()

        # Step 3: Extract and display
        current = weather_data.get("current_weather")

        if not current:
            print("Weather data unavailable.")
            return

        temperature = current["temperature"]
        windspeed = current["windspeed"]

        print("\nWeather Information")
        print(f"Location: {location_name}")
        print(f"Temperature: {temperature}°C")
        print(f"Wind Speed: {windspeed} km/h")

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
    except KeyError:
        print("Unexpected response format from API.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    print("Weather App (API Integration)")
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    get_weather(city)


if __name__ == "__main__":
    main()

