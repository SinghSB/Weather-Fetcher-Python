import requests
import urllib.parse

def weather_fetcher(target_city):
    # Encode spaces and special characters before adding the city to the URL.
    url = "https://wttr.in/" + urllib.parse.quote(target_city)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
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