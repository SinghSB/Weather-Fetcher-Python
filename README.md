# Weather Fetcher

A command-line Python app that fetches current weather and the next hour's rain chance from wttr.in.

## Setup

Requires Python 3 and an internet connection.

On macOS or Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required package:

```sh
python -m pip install -r requirements.txt
```

## Run

```sh
python WeatherFetcher.py
```

Enter a city name when prompted. Type `quit` to exit.

## Weather data and availability

Weather data comes from wttr.in, a free third-party service. If the service is unavailable or the network request fails, the app displays an error message instead of weather data. If a request times out, it displays a timeout message.

## Example

Weather values vary by location and time.

```text
Enter a city name or type 'quit' to exit: London

        Current Weather for London
        --------------------------
        "Temperature": 12C,
        "Description": Partly cloudy,
        "Wind Speed": 15km/h,
        "Chance of Rain in the Next Hour": 20%
        --------------------------
```
