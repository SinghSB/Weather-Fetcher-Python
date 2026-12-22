#Requests module will help us fetch info from the internet
import requests 

#Creating a function to fetch weather data for a given city
def weather_fetcher(target_city):
    url = "https://wttr.in/" + target_city
    #Handles errors that may occur due to network issues or invalid city names
    try:
        response = requests.get(url, timeout=10)  # Set a timeout for the request so the app doesn't hang indefinitely
        response.raise_for_status()  # Raise an error for bad responses
        return response.text  # Return the weather data as text
    except requests.Timeout:
        return f"The weather service took too long to fetch weather data for {target_city}. Please try again later."
    except requests.RequestException as e:
        return f"Error fetching weather data for {target_city}. Please check the city name or your internet connection." + "\n" + f"Details: {e}"

def main():
    #While loops so that the app does not close after one search and allows the user to search for multiple cities
    while True:
        user_input = input("Enter a city name or type 'quit' to exit: ")
        if user_input.lower() == 'quit':
            break
        weather_report = weather_fetcher(user_input)
        print(weather_report)

if __name__ == "__main__":
    main()