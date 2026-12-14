import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

# Helper function to extract location coordinates from geocoding data
def get_location_coordinates(location_data):
    if "results" not in location_data:
        return None

    if len(location_data["results"]) == 0:
        return None

    location = location_data["results"][0]

    return {
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }


def load_location_coordinates(location_name):
    geocoding_url = (
        "https://geocoding-api.open-meteo.com/v1/search?"
        "name=" + location_name
    )

    try:
        with urlopen(geocoding_url, timeout=10) as response:
            location_data = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError) as error:
        print("Could not load location data:", error)
        return None

    return get_location_coordinates(location_data)

# Helper function to build the weather API URL for a given latitude and longitude
def build_weather_url(latitude, longitude):
    return (
        "https://api.open-meteo.com/v1/forecast?"
        "latitude=" + str(latitude) +
        "&longitude=" + str(longitude) +
        "&current=temperature_2m,apparent_temperature,precipitation,rain,showers,"
        "snowfall,weather_code,wind_speed_10m,wind_gusts_10m"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min,"
        "precipitation_probability_max,precipitation_sum,rain_sum,showers_sum,"
        "snowfall_sum,wind_speed_10m_max,wind_gusts_10m_max,uv_index_max,sunrise,sunset"
        "&forecast_days=3&timezone=auto"
    )

# Loads weather data from the Open-Meteo API for a given latitude and longitude.
def load_weather_data(latitude, longitude):
    weather_url = build_weather_url(latitude, longitude)

    try:
        with urlopen(weather_url, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError) as error:
        print("Could not load weather data:", error)
        return None

 # Helper function to check if actual and expected values are equal and print the result of the test.
def check_equal(description, actual, expected):
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)

# Test functions for weather_api.py
def test_get_location_coordinates():
    sample_location_data = {
        "results": [
            {
                "latitude": -42.8821,
                "longitude": 147.3272
            }
        ]
    }

    expected = {
        "latitude": -42.8821,
        "longitude": 147.3272
    }

    actual = get_location_coordinates(sample_location_data)
    check_equal("location coordinates", actual, expected)

    actual = get_location_coordinates({})
    check_equal("missing location results", actual, None)

    actual = get_location_coordinates({"results": []})
    check_equal("empty location results", actual, None)

# Test function for build_weather_url
def test_build_weather_url():
    expected = (
        "https://api.open-meteo.com/v1/forecast?"
        "latitude=-42.8821&longitude=147.3272"
        "&current=temperature_2m,apparent_temperature,precipitation,rain,showers,"
        "snowfall,weather_code,wind_speed_10m,wind_gusts_10m"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min,"
        "precipitation_probability_max,precipitation_sum,rain_sum,showers_sum,"
        "snowfall_sum,wind_speed_10m_max,wind_gusts_10m_max,uv_index_max,sunrise,sunset"
        "&forecast_days=3&timezone=auto"
    )

    actual = build_weather_url(-42.8821, 147.3272)
    check_equal("weather URL", actual, expected)

# Runs all test functions from weather_api.py
def run_tests():
    print()
    print("weather_api.py tests")
    test_get_location_coordinates()
    test_build_weather_url()

