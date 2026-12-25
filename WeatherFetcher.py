import requests
import urllib.parse

def weather_fetcher(target_city):
    # Request JSON and encode city names with spaces or special characters.
    url = "https://wttr.in/" + urllib.parse.quote(target_city) + "?format=j1"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        weather_data = response.json()

        # Rain chance comes from the first hourly entry; other values are current conditions.
        temp_celsius = weather_data['current_condition'][0]['temp_C']
        weather_desc = weather_data['current_condition'][0]['weatherDesc'][0]['value']
        wind_speed_kmph = weather_data['current_condition'][0]['windspeedKmph']
        rain_chance = weather_data['weather'][0]['hourly'][0]['chanceofrain']

        return f"""
        Current Weather for {target_city.title()}
        --------------------------
        "Temperature": {temp_celsius}C,
        "Description": {weather_desc.strip()},
        "Wind Speed": {wind_speed_kmph}km/h,
        "Chance of Rain in the Next Hour": {rain_chance}%
        --------------------------
        """

    except requests.Timeout:
        return f"The weather service took too long to fetch weather data for {target_city}. Please try again later."
    except requests.RequestException as e:
        return f"Error fetching weather data for {target_city}. Please check the city name or your internet connection." + "\n" + f"Details: {e}"

def main():
    # Keep prompting so users can search multiple cities in one run.
    while True:
        user_input = input("Enter a city name or type 'quit' to exit: ")
        if user_input.lower() == 'quit':
            break
        elif len(user_input.strip()) == 0:
            print("Sorry, we can't fetch weather data for an empty city name. Please enter a valid city name.")
            continue
        weather_report = weather_fetcher(user_input)
        print(weather_report)

if __name__ == "__main__":
    main()