# weather_tools.py
def weather_code_description(weather_code):
    if weather_code == 0:
        return "Clear sky"
    elif weather_code == 1:
        return "Mainly clear"
    elif weather_code == 2:
        return "Partly cloudy"
    elif weather_code == 3:
        return "Overcast"
    elif weather_code == 45 or weather_code == 48:
        return "Fog"
    elif weather_code == 51 or weather_code == 53 or weather_code == 55:
        return "Drizzle"
    elif weather_code == 56 or weather_code == 57:
        return "Freezing drizzle"
    elif weather_code == 61 or weather_code == 63 or weather_code == 65:
        return "Rain"
    elif weather_code == 66 or weather_code == 67:
        return "Freezing rain"
    elif weather_code == 71 or weather_code == 73 or weather_code == 75:
        return "Snowfall"
    elif weather_code == 77:
        return "Snow grains"
    elif weather_code == 80 or weather_code == 81 or weather_code == 82:
        return "Rain showers"
    elif weather_code == 85 or weather_code == 86:
        return "Snow showers"
    elif weather_code == 95:
        return "Thunderstorm"
    elif weather_code == 96 or weather_code == 99:
        return "Thunderstorm with hail"
    else:
        return "Unknown weather condition"

# Helper function to format the current weather data for display
def format_current_weather(weather_data, location_name):
    if "current" not in weather_data:
        return "Weather data is unavailable."

    current = weather_data["current"]

    return (
        "Current weather in " + location_name + "\n"
        "Observed at: " + str(current["time"]) + "\n"
        "Conditions: " + weather_code_description(current["weather_code"]) + "\n"
        "Temperature: " + str(current["temperature_2m"]) + " C\n"
        "Feels like: " + str(current["apparent_temperature"]) + " C\n"
        "Precipitation: " + str(current["precipitation"]) + " mm\n"
        "Rain: " + str(current["rain"]) + " mm\n"
        "Showers: " + str(current["showers"]) + " mm\n"
        "Snowfall: " + str(current["snowfall"]) + " cm\n"
        "Wind speed: " + str(current["wind_speed_10m"]) + " km/h\n"
        "Wind gusts: " + str(current["wind_gusts_10m"]) + " km/h"
    )

# Helper function to format the three-day forecast for display
def format_three_day_forecast(weather_data):
    if "daily" not in weather_data:
        return "Forecast data is unavailable."

    daily = weather_data["daily"]
    forecast_text = "Three-day forecast\n"

    for index in range(len(daily["time"])):
        date = daily["time"][index]
        conditions = weather_code_description(daily["weather_code"][index])
        maximum = daily["temperature_2m_max"][index]
        minimum = daily["temperature_2m_min"][index]
        precipitation = daily["precipitation_probability_max"][index]
        snowfall = daily["snowfall_sum"][index]
        wind = daily["wind_speed_10m_max"][index]
        uv_index = daily["uv_index_max"][index]

        forecast_text = (
            forecast_text +
            str(date) + "  " + conditions +
            "  Max: " + str(maximum) + " C" +
            "  Min: " + str(minimum) + " C" +
            "  Precipitation chance: " + str(precipitation) + "%" +
            "  Snow: " + str(snowfall) + " cm" +
            "  Max wind: " + str(wind) + " km/h" +
            "  UV: " + str(uv_index) + "\n"
        )

    return forecast_text

# Helper function to get the index of the selected day in the forecast data
def get_day_index(day_choice):
    if day_choice == "1":
        return 0
    elif day_choice == "2":
        return 1
    elif day_choice == "3":
        return 2
    else:
        return None

# Helper function to format the detailed forecast for a specific day
def format_detailed_day(weather_data, day_choice):
    if "daily" not in weather_data:
        return "Forecast data is unavailable."

    day_index = get_day_index(day_choice)

    if day_index is None:
        return "Invalid day choice."

    daily = weather_data["daily"]

    return (
        "Detailed forecast for " + str(daily["time"][day_index]) + "\n"
        "Conditions: " + weather_code_description(daily["weather_code"][day_index]) + "\n"
        "Maximum temperature: " + str(daily["temperature_2m_max"][day_index]) + " C\n"
        "Minimum temperature: " + str(daily["temperature_2m_min"][day_index]) + " C\n"
        "Maximum precipitation probability: " +
        str(daily["precipitation_probability_max"][day_index]) + "%\n"
        "Total precipitation: " + str(daily["precipitation_sum"][day_index]) + " mm\n"
        "Rain: " + str(daily["rain_sum"][day_index]) + " mm\n"
        "Showers: " + str(daily["showers_sum"][day_index]) + " mm\n"
        "Snowfall: " + str(daily["snowfall_sum"][day_index]) + " cm\n"
        "Maximum wind speed: " + str(daily["wind_speed_10m_max"][day_index]) + " km/h\n"
        "Maximum wind gusts: " + str(daily["wind_gusts_10m_max"][day_index]) + " km/h\n"
        "Maximum UV index: " + str(daily["uv_index_max"][day_index]) + "\n"
        "Sunrise: " + str(daily["sunrise"][day_index]) + "\n"
        "Sunset: " + str(daily["sunset"][day_index])
    )

# Helper function to get the wind speed limit based on the user's choice
def get_wind_limit(wind_choice):
    if wind_choice == "1":
        return 20
    elif wind_choice == "2":
        return 40
    elif wind_choice == "3":
        return None
    else:
        return None

# Helper function to provide a description of the expected duration based on the user's choice
def duration_description(duration_choice):
    if duration_choice == "1":
        return "less than 1 hour"
    elif duration_choice == "2":
        return "1 to 3 hours"
    elif duration_choice == "3":
        return "more than 3 hours"
    else:
        return "unspecified duration"

 # Asks the user for their outdoor activity and returns the activity name as a string.
def activity_weather_message(
    weather_data,
    day_choice,
    activity_name,
    dry_choice,
    snow_choice,
    wind_choice,
    duration_choice
):
    if "daily" not in weather_data:
        return "Forecast data is unavailable."

    day_index = get_day_index(day_choice)

    if day_index is None:
        return "Invalid day choice."

    daily = weather_data["daily"]
    date = daily["time"][day_index]
    conditions = weather_code_description(daily["weather_code"][day_index])
    maximum = daily["temperature_2m_max"][day_index]
    minimum = daily["temperature_2m_min"][day_index]
    precipitation_probability = daily["precipitation_probability_max"][day_index]
    rain = daily["rain_sum"][day_index]
    showers = daily["showers_sum"][day_index]
    snowfall = daily["snowfall_sum"][day_index]
    wind = daily["wind_speed_10m_max"][day_index]
    gusts = daily["wind_gusts_10m_max"][day_index]
    uv_index = daily["uv_index_max"][day_index]
    sunrise = daily["sunrise"][day_index]
    sunset = daily["sunset"][day_index]
    wind_limit = get_wind_limit(wind_choice)
    concern_count = 0

    message = (
        "Activity weather check\n"
        "Activity: " + activity_name + "\n"
        "Date: " + str(date) + "\n"
        "Expected conditions: " + conditions + "\n"
        "Temperature range: " + str(minimum) + " C to " + str(maximum) + " C\n"
        "Planned duration: " + duration_description(duration_choice) + "\n"
    )

    if dry_choice == "1":
        if precipitation_probability > 50 or rain > 0 or showers > 0:
            message = (
                message +
                "Dry-condition check: The forecast may not match your preference. " +
                "Precipitation chance is " + str(precipitation_probability) +
                "%, rain is " + str(rain) + " mm and showers are " +
                str(showers) + " mm.\n"
            )
            concern_count = concern_count + 1
        else:
            message = message + "Dry-condition check: No rain or showers are shown in this daily forecast.\n"
    else:
        message = (
            message +
            "Rain information: " + str(precipitation_probability) +
            "% maximum chance, " + str(rain) + " mm rain and " +
            str(showers) + " mm showers.\n"
        )

    if snow_choice == "1":
        if snowfall > 0:
            message = (
                message +
                "Snow check: " + str(snowfall) +
                " cm of snowfall is forecast and you said snow would affect the activity.\n"
            )
            concern_count = concern_count + 1
        else:
            message = message + "Snow check: No snowfall is shown in this daily forecast.\n"
    else:
        message = message + "Snow information: " + str(snowfall) + " cm forecast.\n"

    if wind_limit is None:
        message = (
            message +
            "Wind information: maximum wind " + str(wind) +
            " km/h and maximum gusts " + str(gusts) + " km/h.\n"
        )
    else:
        if wind > wind_limit:
            message = (
                message +
                "Wind check: maximum wind is " + str(wind) +
                " km/h, above your selected limit of " + str(wind_limit) + " km/h.\n"
            )
            concern_count = concern_count + 1
        else:
            message = (
                message +
                "Wind check: maximum wind is " + str(wind) +
                " km/h, within your selected limit of " + str(wind_limit) + " km/h.\n"
            )

    if duration_choice == "2" or duration_choice == "3":
        message = (
            message +
            "Longer-outdoor-plan information: maximum UV index is " + str(uv_index) +
            ", sunrise is " + str(sunrise) + " and sunset is " + str(sunset) + ".\n"
        )

    if concern_count == 0:
        message = message + "Overall: None of the weather limits you selected were exceeded."
    else:
        message = (
            message +
            "Overall: " + str(concern_count) +
            " of your selected weather preferences may be affected."
        )

    return message

# Helper function to check if actual and expected values are equal and print the result of the test.
def check_equal(description, actual, expected):
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)

 # Returns a sample weather data dictionary for testing purposes.
def sample_weather_data():
    return {
        "current": {
            "time": "2026-09-17T12:00",
            "temperature_2m": 18.0,
            "apparent_temperature": 17.0,
            "precipitation": 0.2,
            "rain": 0.2,
            "showers": 0.0,
            "snowfall": 0.0,
            "weather_code": 61,
            "wind_speed_10m": 12.0,
            "wind_gusts_10m": 20.0
        },
        "daily": {
            "time": ["2026-09-17", "2026-09-18", "2026-09-19"],
            "weather_code": [2, 61, 71],
            "temperature_2m_max": [20.0, 22.0, 4.0],
            "temperature_2m_min": [11.0, 12.0, -2.0],
            "precipitation_probability_max": [20, 50, 70],
            "precipitation_sum": [0.0, 3.0, 8.0],
            "rain_sum": [0.0, 3.0, 0.0],
            "showers_sum": [0.0, 0.5, 0.0],
            "snowfall_sum": [0.0, 0.0, 6.0],
            "wind_speed_10m_max": [15.0, 25.0, 45.0],
            "wind_gusts_10m_max": [22.0, 38.0, 62.0],
            "uv_index_max": [3.0, 5.0, 2.0],
            "sunrise": [
                "2026-09-17T06:10",
                "2026-09-18T06:08",
                "2026-09-19T06:07"
            ],
            "sunset": [
                "2026-09-17T18:05",
                "2026-09-18T18:06",
                "2026-09-19T18:07"
            ]
        }
    }

 # Runs all test functions from weather_tools.py 
def test_weather_code_description():
    check_equal("clear weather code", weather_code_description(0), "Clear sky")
    check_equal("rain weather code", weather_code_description(63), "Rain")
    check_equal("snow weather code", weather_code_description(71), "Snowfall")
    check_equal("unknown weather code", weather_code_description(500), "Unknown weather condition")

 # Test function for format_current_weather
def test_format_current_weather():
    data = sample_weather_data()
    expected = (
        "Current weather in Hobart\n"
        "Observed at: 2026-09-17T12:00\n"
        "Conditions: Rain\n"
        "Temperature: 18.0 C\n"
        "Feels like: 17.0 C\n"
        "Precipitation: 0.2 mm\n"
        "Rain: 0.2 mm\n"
        "Showers: 0.0 mm\n"
        "Snowfall: 0.0 cm\n"
        "Wind speed: 12.0 km/h\n"
        "Wind gusts: 20.0 km/h"
    )

    actual = format_current_weather(data, "Hobart")
    check_equal("format current weather", actual, expected)

    actual = format_current_weather({}, "Hobart")
    check_equal("missing current weather", actual, "Weather data is unavailable.")

# Test function for format_three_day_forecast
def test_format_three_day_forecast():
    data = sample_weather_data()
    expected = (
        "Three-day forecast\n"
        "2026-09-17  Partly cloudy  Max: 20.0 C  Min: 11.0 C  Precipitation chance: 20%  Snow: 0.0 cm  Max wind: 15.0 km/h  UV: 3.0\n"
        "2026-09-18  Rain  Max: 22.0 C  Min: 12.0 C  Precipitation chance: 50%  Snow: 0.0 cm  Max wind: 25.0 km/h  UV: 5.0\n"
        "2026-09-19  Snowfall  Max: 4.0 C  Min: -2.0 C  Precipitation chance: 70%  Snow: 6.0 cm  Max wind: 45.0 km/h  UV: 2.0\n"
    )

    actual = format_three_day_forecast(data)
    check_equal("format three-day forecast", actual, expected)

    actual = format_three_day_forecast({})
    check_equal("missing daily forecast", actual, "Forecast data is unavailable.")

# Test function for get_day_index
def test_get_day_index():
    check_equal("first forecast day", get_day_index("1"), 0)
    check_equal("last forecast day", get_day_index("3"), 2)
    check_equal("invalid forecast day", get_day_index("9"), None)

# Test function for format_detailed_day
def test_format_detailed_day():
    data = sample_weather_data()
    expected = (
        "Detailed forecast for 2026-09-19\n"
        "Conditions: Snowfall\n"
        "Maximum temperature: 4.0 C\n"
        "Minimum temperature: -2.0 C\n"
        "Maximum precipitation probability: 70%\n"
        "Total precipitation: 8.0 mm\n"
        "Rain: 0.0 mm\n"
        "Showers: 0.0 mm\n"
        "Snowfall: 6.0 cm\n"
        "Maximum wind speed: 45.0 km/h\n"
        "Maximum wind gusts: 62.0 km/h\n"
        "Maximum UV index: 2.0\n"
        "Sunrise: 2026-09-19T06:07\n"
        "Sunset: 2026-09-19T18:07"
    )

    actual = format_detailed_day(data, "3")
    check_equal("detailed third day", actual, expected)

    actual = format_detailed_day(data, "9")
    check_equal("invalid detailed day", actual, "Invalid day choice.")

# Test function for get_wind_limit
def test_get_wind_limit():
    check_equal("20 km/h wind limit", get_wind_limit("1"), 20)
    check_equal("40 km/h wind limit", get_wind_limit("2"), 40)
    check_equal("no wind limit", get_wind_limit("3"), None)

# Test function for duration_description
def test_duration_description():
    check_equal("short duration", duration_description("1"), "less than 1 hour")
    check_equal("long duration", duration_description("3"), "more than 3 hours")

# Test function for activity_weather_message
def test_activity_weather_message():
    data = sample_weather_data()

    expected = (
        "Activity weather check\n"
        "Activity: football\n"
        "Date: 2026-09-19\n"
        "Expected conditions: Snowfall\n"
        "Temperature range: -2.0 C to 4.0 C\n"
        "Planned duration: more than 3 hours\n"
        "Dry-condition check: The forecast may not match your preference. Precipitation chance is 70%, rain is 0.0 mm and showers are 0.0 mm.\n"
        "Snow check: 6.0 cm of snowfall is forecast and you said snow would affect the activity.\n"
        "Wind check: maximum wind is 45.0 km/h, above your selected limit of 40 km/h.\n"
        "Longer-outdoor-plan information: maximum UV index is 2.0, sunrise is 2026-09-19T06:07 and sunset is 2026-09-19T18:07.\n"
        "Overall: 3 of your selected weather preferences may be affected."
    )

    actual = activity_weather_message(
        data,
        "3",
        "football",
        "1",
        "1",
        "2",
        "3"
    )
    check_equal("activity with several concerns", actual, expected)

    expected = (
        "Activity weather check\n"
        "Activity: picnic\n"
        "Date: 2026-09-17\n"
        "Expected conditions: Partly cloudy\n"
        "Temperature range: 11.0 C to 20.0 C\n"
        "Planned duration: less than 1 hour\n"
        "Dry-condition check: No rain or showers are shown in this daily forecast.\n"
        "Snow check: No snowfall is shown in this daily forecast.\n"
        "Wind check: maximum wind is 15.0 km/h, within your selected limit of 20 km/h.\n"
        "Overall: None of the weather limits you selected were exceeded."
    )

    actual = activity_weather_message(
        data,
        "1",
        "picnic",
        "1",
        "1",
        "1",
        "1"
    )
    check_equal("activity with no selected concerns", actual, expected)

 # Runs all test functions from weather_tools.py
def run_tests():
    print()
    print("weather_tools.py tests")
    test_weather_code_description()
    test_format_current_weather()
    test_format_three_day_forecast()
    test_get_day_index()
    test_format_detailed_day()
    test_get_wind_limit()
    test_duration_description()
    test_activity_weather_message()
