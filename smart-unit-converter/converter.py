
"""
Smart Unit Converter - Command Line Application
Supports length, weight, and temperature conversions.
"""


def convert_length(value, from_unit, to_unit):
    """Convert length between km, m, cm, and inch."""
    factors = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown length unit.")

    return value * factors[from_unit] / factors[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert weight between kg, g, and lb."""
    factors = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown weight unit.")

    return value * factors[from_unit] / factors[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit, and Kelvin."""
    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    if from_unit not in ("C", "F", "K") or to_unit not in ("C", "F", "K"):
        raise ValueError("Unknown temperature unit.")

    # Convert the input temperature to Kelvin.
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")

    # Convert Kelvin to the target unit.
    if to_unit == "C":
        return kelvin - 273.15
    elif to_unit == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    else:
        return kelvin


def get_number():
    """Read a valid numeric value from the user."""
    while True:
        try:
            return float(input("Enter value: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
        except (EOFError, KeyboardInterrupt):
            print("\nInput cancelled.")
            raise SystemExit


def main():
    """Display the menu and run the unit converter."""
    print("\n===== SMART UNIT CONVERTER =====")

    while True:
        print("\nSelect a category:")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        try:
            choice = input("Enter your choice (1-4): ").strip()

            if choice == "4":
                print("Thank you for using Smart Unit Converter!")
                break

            if choice not in ("1", "2", "3"):
                print("Invalid choice! Please select 1, 2, 3 or 4.")
                continue

            value = get_number()

            if choice == "1":
                print("Units: km, m, cm, inch")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                result = convert_length(value, from_unit, to_unit)

            elif choice == "2":
                print("Units: kg, g, lb")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                result = convert_weight(value, from_unit, to_unit)

            else:
                print("Units: C, F, K")
                from_unit = input("Convert from: ").strip()
                to_unit = input("Convert to: ").strip()
                result = convert_temperature(value, from_unit, to_unit)

            print(f"\nResult: {value:g} {from_unit} = {result:.4f} {to_unit}")

        except ValueError as error:
            print(f"Error: {error}")

        except (EOFError, KeyboardInterrupt):
            print("\nExiting converter. Goodbye!")
            break


if __name__ == "__main__":
    main()
