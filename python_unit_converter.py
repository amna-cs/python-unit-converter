# ==========================================================
#             PYTHON UNIT CONVERTER
# ----------------------------------------------------------
# Author : Amna
# Description:
# A menu-driven unit converter that performs
# Temperature, Length, Weight and Time conversions.
# ==========================================================


def show_menu():
    print("\n===================================")
    print("         UNIT CONVERTER")
    print("===================================")
    print("1. Temperature Converter")
    print("2. Length Converter")
    print("3. Weight Converter")
    print("4. Time Converter")
    print("5. Exit")
    print("===================================")


while True:

    show_menu()

    try:
        choice = int(input("Enter your choice (1-5): "))
    except ValueError:
        print("\nInvalid input! Please enter a number.")
        continue

    # Exit
    if choice == 5:
        print("\nThank you for using Unit Converter.")
        break

    # Invalid Choice
    if choice < 1 or choice > 5:
        print("\nInvalid choice.")
        continue

    # ======================================================
    # TEMPERATURE CONVERTER
    # ======================================================

    if choice == 1:

        while True:

            print("\n===================================")
            print("     TEMPERATURE CONVERTER")
            print("===================================")
            print("1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            print("3. Celsius to Kelvin")
            print("4. Kelvin to Celsius")
            print("5. Back")
            print("===================================")

            try:
                temp_choice = int(input("Enter your choice: "))
            except ValueError:
                print("\nInvalid input.")
                continue

            if temp_choice == 5:
                break

            if temp_choice < 1 or temp_choice > 5:
                print("\nInvalid choice.")
                continue

            try:
                value = float(input("Enter temperature: "))
            except ValueError:
                print("\nInvalid number.")
                continue

            if temp_choice == 1:
                result = (value * 9 / 5) + 32
                print(f"\nResult: {value} °C = {result:.2f} °F")

            elif temp_choice == 2:
                result = (value - 32) * 5 / 9
                print(f"\nResult: {value} °F = {result:.2f} °C")

            elif temp_choice == 3:
                result = value + 273.15
                print(f"\nResult: {value} °C = {result:.2f} K")

            elif temp_choice == 4:
                result = value - 273.15
                print(f"\nResult: {value} K = {result:.2f} °C")

    # ======================================================
    # LENGTH CONVERTER
    # ======================================================

    elif choice == 2:

        while True:

            print("\n===================================")
            print("        LENGTH CONVERTER")
            print("===================================")
            print("1. Metres to Kilometres")
            print("2. Kilometres to Metres")
            print("3. Metres to Centimetres")
            print("4. Centimetres to Metres")
            print("5. Back")
            print("===================================")

            try:
                length_choice = int(input("Enter your choice: "))
            except ValueError:
                print("\nInvalid input.")
                continue

            if length_choice == 5:
                break

            if length_choice < 1 or length_choice > 5:
                print("\nInvalid choice.")
                continue

            try:
                value = float(input("Enter value: "))
            except ValueError:
                print("\nInvalid number.")
                continue

            if length_choice == 1:
                result = value / 1000
                print(f"\nResult: {value} m = {result:.2f} km")

            elif length_choice == 2:
                result = value * 1000
                print(f"\nResult: {value} km = {result:.2f} m")

            elif length_choice == 3:
                result = value * 100
                print(f"\nResult: {value} m = {result:.2f} cm")

            elif length_choice == 4:
                result = value / 100
                print(f"\nResult: {value} cm = {result:.2f} m")

    # ======================================================
    # WEIGHT CONVERTER
    # ======================================================

    elif choice == 3:

        while True:

            print("\n===================================")
            print("        WEIGHT CONVERTER")
            print("===================================")
            print("1. Kilograms to Grams")
            print("2. Grams to Kilograms")
            print("3. Kilograms to Pounds")
            print("4. Pounds to Kilograms")
            print("5. Back")
            print("===================================")

            try:
                weight_choice = int(input("Enter your choice: "))
            except ValueError:
                print("\nInvalid input.")
                continue

            if weight_choice == 5:
                break

            if weight_choice < 1 or weight_choice > 5:
                print("\nInvalid choice.")
                continue

            try:
                value = float(input("Enter value: "))
            except ValueError:
                print("\nInvalid number.")
                continue

            if weight_choice == 1:
                result = value * 1000
                print(f"\nResult: {value} kg = {result:.2f} g")

            elif weight_choice == 2:
                result = value / 1000
                print(f"\nResult: {value} g = {result:.2f} kg")

            elif weight_choice == 3:
                result = value * 2.20462
                print(f"\nResult: {value} kg = {result:.2f} lb")

            elif weight_choice == 4:
                result = value / 2.20462
                print(f"\nResult: {value} lb = {result:.2f} kg")

    # ======================================================
    # TIME CONVERTER
    # ======================================================

    elif choice == 4:

        while True:

            print("\n===================================")
            print("         TIME CONVERTER")
            print("===================================")
            print("1. Seconds to Minutes")
            print("2. Minutes to Seconds")
            print("3. Hours to Minutes")
            print("4. Minutes to Hours")
            print("5. Back")
            print("===================================")

            try:
                time_choice = int(input("Enter your choice: "))
            except ValueError:
                print("\nInvalid input.")
                continue

            if time_choice == 5:
                break

            if time_choice < 1 or time_choice > 5:
                print("\nInvalid choice.")
                continue

            try:
                value = float(input("Enter value: "))
            except ValueError:
                print("\nInvalid number.")
                continue

            if time_choice == 1:
                result = value / 60
                print(f"\nResult: {value} sec = {result:.2f} min")

            elif time_choice == 2:
                result = value * 60
                print(f"\nResult: {value} min = {result:.2f} sec")

            elif time_choice == 3:
                result = value * 60
                print(f"\nResult: {value} hr = {result:.2f} min")

            elif time_choice == 4:
                result = value / 60
                print(f"\nResult: {value} min = {result:.2f} hr")


# ==========================================================
# End of Program
# ==========================================================