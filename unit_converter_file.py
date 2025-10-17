import time
from datetime import datetime

HISTORY_FILE = "history.txt"

#Conversion Functions----------------------------------
def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

#Function to save history-----------------------------------

def save_history(entry):
    with open(HISTORY_FILE, "a") as file:
        file.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {entry}\n")

def view_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            lines = file.readlines()
            if not lines:
                print("\nNo conversion history found.\n")
            else:
                print("\n-------------conversion history--------------")
                for line in lines:
                    print(line.strip())
                print()

    except FileNotFoundError:
        print("\nNo conversion history found.\n")


#Main Program Loop------------------------------------------------

while True:
    print("\nWelcome to Unit Conversion\n")
    print("1. Convert Units")
    print("2. View Conversion History")
    print("3. Exit")

    choice = input("Enter your choice(1-3): ")
    if choice == "1":
        print("Conversion types")
        print("1. Distance(km------>Miles)")
        print("2. Temperature(Celsius------>Fahrenheit)")
        print("3. Weight(kg-------->Pounds)")

        conv_type = input("Choose conversion type(1-3): ")

        try:
            if conv_type == "1":
                value = float(input("Enter conversion value: "))
                unit = input("Convert from (miles/km: )").lower()
                if unit == "km":
                    result = km_to_miles(value)
                    print(f"{value}km = {result:.2f} miles\n")
                    save_history(f"{value}km ---> {result:.2f} miles")

                elif unit == "miles":
                    result = miles_to_km(value)
                    print(f"{value}miles = {result:.2f} km\n")
                    save_history(f"{value} miles ---> {result:.2f} km")

                else:
                    print("Invalid unit\n")


            elif conv_type == "2":
                value = float(input("Enter conversion value: "))
                unit = input("Convert from (C/F: )").lower()
                if unit == "c":
                    result = celsius_to_fahrenheit(value)
                    print(f"{value} Celsius = {result:.2f} Fahrenheit\n")
                    save_history(f"{value}°C -> {result:.2f}°F")

                elif unit == "f":
                    result = fahrenheit_to_celsius(value)
                    print(f"{value}°F = {result:.2f}°C\n")
                    save_history(f"{value}°F -> {result:.2f}°C")

                else:
                    print("⚠️ Invalid unit.\n")

            elif conv_type == "3":
                value = float(input("Enter conversion value: "))
                unit = input("Convert from (kg/pounds: )").lower()
                if unit == "kg":
                    result = kg_to_pounds(value)
                    print(f"{value}kg = {result:.2f} pounds\n")
                    save_history(f"{value} kg -> {result:.2f} pounds")
                elif unit == "pounds":
                    result = pounds_to_kg(value)
                    print(f"{value}pounds = {result:.2f} kg\n")
                    save_history(f"{value} pounds -> {result:.2f} kg")

                else:
                    print("Invalid unit.\n")

            else:
                print("Invalid conversion type.\n")

        except ValueError:
            print("Invalid input, please enter a number.\n")

    elif choice == "2":
        print("\nConversion History:")
        view_history()

    elif choice == "3":
        print("\nExiting...\n")
        break

    else:
        print("<UNK> Invalid choice, please enter a number(1-3).\n")

    time.sleep(1)




