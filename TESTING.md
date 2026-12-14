# Testing

This project contains built-in test functions in `main.py`, `weather_api.py` and `weather_tools.py`.

## Run the tests

1. Open a terminal in the project folder.
2. Run `python main.py` (or `python3 main.py` / `py main.py`, depending on your system).
3. Select **2. Run tests** from the start menu.

The checks use fixed sample dictionaries and expected values, so they do not require a live API connection.

## Verified checks

When the uploaded source files were run while preparing this GitHub package, **34 checks reported `PASS`** across:

- Location-coordinate extraction and weather URL construction.
- Weather-condition descriptions.
- Current-weather and three-day forecast formatting.
- Forecast-day selection and detailed forecast formatting.
- Wind preference and activity-duration options.
- Activity preference comparisons.
- Main-menu and input validation.

The test helpers print `PASS` or `FAIL` messages. Review the terminal output after running the tests.

## Suggested manual checks

These are additional checks you can perform with an internet connection; they are not being claimed as completed:

- Search for a single-word location such as `Hobart`.
- Search for a multi-word location using `+`, such as `New+York`.
- View current weather and the three-day forecast.
- Open each of the three detailed forecast days.
- Try activity preferences with different dry-weather, snowfall and wind selections.
- Change to another location from the planner menu.
- Enter invalid menu choices and confirm that the program asks again or reports an invalid choice.
