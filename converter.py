def km_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def main():
    while True:
        print("Unit Converter")
        print("1. km to miles")
        print("2. kg to pounds")
        print("3. Celsius to Fahrenheit")
        print("4. Quit")

        choice = input("Choose (1-4): ").strip()

        if choice == "4":
            print("Bye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please enter 1, 2, 3 or 4.")
            print()
            continue

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Please enter a number.")
            print()
            continue

        if choice == "1":
            result = km_to_miles(value)
            print(f"{value:.2f} km = {result:.2f} miles")
        elif choice == "2":
            result = kg_to_pounds(value)
            print(f"{value:.2f} kg = {result:.2f} pounds")
        else:
            result = celsius_to_fahrenheit(value)
            print(f"{value:.2f} C = {result:.2f} F")

        print()

if __name__ == "__main__":
    main()
