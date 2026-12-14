# Weather Activity Planner

A command-line Python project that helps someone compare a three-day weather forecast with their preferences for an outdoor activity.

**Development period:** September–October 2026  
**Language:** Python  
**Weather data:** Open-Meteo Geocoding API and Forecast API

## What it does

The program lets a user:

- Search for a location using the Open-Meteo geocoding service.
- View current weather, including temperature, apparent temperature, precipitation, rain, showers, snowfall, wind speed and wind gusts.
- View a three-day forecast overview.
- Select a forecast day to see more detailed weather information, including precipitation, wind, UV index, sunrise and sunset.
- Enter an outdoor activity and compare the forecast with preferences for dry conditions, snowfall, maximum wind speed and time spent outdoors.
- Change location without restarting the program.

The activity check reports which of the user's selected preferences may be affected by the forecast. It is a planning aid, not an official weather warning or a guarantee that an activity is safe.

## Project structure

```text
weather-activity-planner/
├── main.py
├── weather_api.py
├── weather_tools.py
├── README.md
├── TESTING.md
├── GENAI_DISCLOSURE.md
├── .gitignore
└── docs/
    └── Weather-Activity-Planner-Design-Document.docx
```

### Python modules

- **`main.py`** — runs the menus, collects user choices and connects the other modules.
- **`weather_api.py`** — builds API requests, retrieves location coordinates and loads forecast data.
- **`weather_tools.py`** — converts weather codes into descriptions and formats current, daily and activity-planning results.

The source is separated into three modules so that API requests and weather-processing logic are kept apart.

## Requirements

- Python 3
- An internet connection when retrieving live location and forecast data

The project uses Python's standard library (`json` and `urllib`). **No third-party pip packages or API key are required.**

## Run the program

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py` (macOS/Linux) or `py main.py` (Windows).

4. Choose **1** to start the planner, **2** to run the built-in tests, or **3** to quit.
5. Enter a location when prompted.

For a multi-word location, enter `+` between words. For example, use `New+York`. This follows the URL-building approach used in this project.

## Run the built-in tests

Start the program and choose **2. Run tests**. The test functions use fixed sample data for predictable checks; they do not need live weather data. See [TESTING.md](TESTING.md) for more information.

In a local run of the uploaded source files while preparing this repository, all **34 built-in checks reported `PASS`**.

## External data and references

This project uses the public Open-Meteo services:

- [Open-Meteo Geocoding API documentation](https://open-meteo.com/en/docs/geocoding-api)
- [Open-Meteo Forecast API documentation](https://open-meteo.com/en/docs)

Weather data availability depends on the external service and an active internet connection.

## Current scope and limitations

- Text-based command-line interface; no graphical interface.
- Forecast display is limited to three days.
- The program uses the first location result returned by geocoding.
- Multi-word place names are entered with `+` between words.
- The activity result compares forecast values with the preferences entered by the user; it does not provide official safety advice.

## Project documentation

The original design proposal is included in [`docs/`](docs/). It records the intended user, project scope, module design, data flow, planned tests and references.
