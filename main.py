import weather_api
import weather_tools

#Checks if the planner choice is valid or not 1-6
def is_valid_planner_choice(choice):
    if choice == "1":
        return True
    elif choice == "2":
        return True
    elif choice == "3":
        return True
    elif choice == "4":
        return True
    elif choice == "5":
        return True
    elif choice == "6":
        return True
    else:
        return False



#Checks if the day choice is valid or not 1-3
def is_valid_day_choice(choice):
    if choice == "1":
        return True
    elif choice == "2":
        return True
    elif choice == "3":
        return True
    else:
        return False




#Checks if the yes/no choice is valid or not 1-2
def is_valid_yes_no_choice(choice):
    if choice == "1":
        return True
    elif choice == "2":
        return True
    else:
        return False

#Checks if the wind choice is valid or not 1-3
def is_valid_wind_choice(choice):
    if choice == "1":
        return True
    elif choice == "2":
        return True
    elif choice == "3":
        return True
    else:
        return False

#Checks if the duration choice is valid or not 1-3
def is_valid_duration_choice(choice):
    return is_valid_day_choice(choice)

#Uses the weather_api module to load the coordinates and weather data for a given location name.
def load_location_weather():
    location_name = input("Enter a location (use + between words, for example New+York): ")

    if location_name == "":
        print("Please enter a location name.")
        return None

    coordinates = weather_api.load_location_coordinates(location_name)

    #Check if coordinates is None, which indicates that the location was not found and return None.
    if coordinates is None:
        print("Location not found.")
        return None

    weather_data = weather_api.load_weather_data(
        coordinates["latitude"],
        coordinates["longitude"]
    )
    #Check if weather_data is None, which indicates that the weather data could not be loaded and return None.
    if weather_data is None:
        return None
    #Returns a dictionary with the location name and weather data, or None if the location is not found or weather data is unavailable.
    return {
        "location_name": location_name,
        "weather_data": weather_data
    }

#Prints the planner menu with the given location name and options for the user to choose from.
def print_planner_menu(location_name):
    print()
    print("Weather Activity Planner -", location_name)
    print("1. Show current weather")
    print("2. Show three-day forecast overview")
    print("3. Show detailed forecast for one day")
    print("4. Plan an outdoor activity")
    print("5. Change location")
    print("6. Return to start menu")

#Asks the user to choose a forecast day and returns the chosen day as a string.
def ask_forecast_day():
    print("1. First forecast day")
    print("2. Second forecast day")
    print("3. Third forecast day")
    choice = input("Choose a forecast day: ")

    while is_valid_day_choice(choice) == False:
        print("Invalid day choice.")
        choice = input("Choose 1, 2, or 3: ")

    return choice

#Asks the user a yes/no question and returns the chosen option as a string.
def ask_yes_no(question):
    print(question)
    print("1. Yes")
    print("2. No")
    choice = input("Choose an option: ")

    while is_valid_yes_no_choice(choice) == False:
        print("Invalid choice.")
        choice = input("Choose 1 for Yes or 2 for No: ")

    return choice

#Asks the user for their wind preference and returns the chosen option as a string.
def ask_wind_preference():
    print("What maximum daily wind speed would you prefer not to exceed?")
    print("1. 20 km/h")
    print("2. 40 km/h")
    print("3. No wind limit")
    choice = input("Choose an option: ")

    while is_valid_wind_choice(choice) == False:
        print("Invalid wind choice.")
        choice = input("Choose 1, 2, or 3: ")

    return choice

#Asks the user for the expected duration of their outdoor activity and returns the chosen option as a string.
def ask_duration():
    print("How long do you expect to be outdoors?")
    print("1. Less than 1 hour")
    print("2. 1 to 3 hours")
    print("3. More than 3 hours")
    choice = input("Choose an option: ")

    while is_valid_duration_choice(choice) == False:
        print("Invalid duration choice.")
        choice = input("Choose 1, 2, or 3: ")

    return choice

#Prints the detailed forecast for a chosen day using the weather_tools module.
def detailed_day_flow(weather_data):
    day_choice = ask_forecast_day()
    print(weather_tools.format_detailed_day(weather_data, day_choice))

#Plans an outdoor activity based on user input and weather data using the weather_tools module.
def activity_flow(weather_data):
    activity_name = input("What outdoor activity are you planning? ")

    if activity_name == "":
        activity_name = "outdoor activity"

    day_choice = ask_forecast_day()
    dry_choice = ask_yes_no("Do you need mostly dry conditions for this activity?")
    snow_choice = ask_yes_no("Would any snowfall be a problem for this activity?")
    wind_choice = ask_wind_preference()
    duration_choice = ask_duration()

    print() 
    print(
        weather_tools.activity_weather_message(
            weather_data,
            day_choice,
            activity_name,
            dry_choice,
            snow_choice,
            wind_choice,
            duration_choice
        )
    )

#Runs the main weather planner loop, allowing the user to choose options and view weather information or plan activities.
def run_weather_planner():
    session = load_location_weather()
    
    if session is None:
        return

    choice = ""

    while choice != "6":
        location_name = session["location_name"]
        weather_data = session["weather_data"]

        print_planner_menu(location_name)
        choice = input("Choose an option: ")

        if choice == "1":
            print(
                weather_tools.format_current_weather(
                    weather_data,
                    location_name
                )
            )
        elif choice == "2":
            print(weather_tools.format_three_day_forecast(weather_data))
        elif choice == "3":
            detailed_day_flow(weather_data)
        elif choice == "4":
            activity_flow(weather_data)
        elif choice == "5":
            new_session = load_location_weather()
            #Checking if new_session is not None if the new location fails to load or weather data is unavailable.
            if new_session is not None:
                session = new_session
        elif choice == "6":
            print("Returning to start menu")
        else:
            print("Invalid choice")

 # Helper function to check if actual and expected values are equal and print the result of the test.
def check_equal(description, actual, expected):
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)

# Test functions for input validation functions
def test_is_valid_planner_choice():
    check_equal("first menu choice", is_valid_planner_choice("1"), True)
    check_equal("last menu choice", is_valid_planner_choice("6"), True)
    check_equal("invalid menu choice", is_valid_planner_choice("9"), False)

# Test functions for input validation functions
def test_input_choice_validation():
    check_equal("valid first day", is_valid_day_choice("1"), True)
    check_equal("invalid day", is_valid_day_choice("9"), False)
    check_equal("valid yes choice", is_valid_yes_no_choice("1"), True)
    check_equal("invalid yes/no choice", is_valid_yes_no_choice("3"), False)
    check_equal("valid no wind limit", is_valid_wind_choice("3"), True)
    check_equal("invalid wind choice", is_valid_wind_choice("8"), False)
    check_equal("valid long duration", is_valid_duration_choice("3"), True)

# Runs all test functions from weather_api, weather_tools, and main.py.
def run_tests():
    weather_api.run_tests()
    weather_tools.run_tests()

    print()
    print("main.py tests")
    test_is_valid_planner_choice()
    test_input_choice_validation()

# Prints the start menu with options for the user to choose from.
def print_start_menu():
    print()
    print("Weather Activity Planner")
    print("1. Start planner")
    print("2. Run tests")
    print("3. Quit")

# Main function that runs the start menu loop, allowing the user to choose options and run the weather planner or tests.
def main():
    choice = ""

    while choice != "3":
        print_start_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            run_weather_planner()
        elif choice == "2":
            run_tests()
        elif choice == "3":
            print("Goodbye")
        else:
            print("Invalid choice")


main()
