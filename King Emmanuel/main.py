import math

# Set default angle mode
angle_mode = 'radians'

# Aliases for unit names
unit_aliases = {
    # Length
    'm': 'meters', 'meter': 'meters', 'meters': 'meters',
'cm': 'centimeters', 'centimeter': 'centimeters', 'centimeters': 'centimeters',
'mm': 'millimeters', 'millimeter': 'millimeters', 'millimeters': 'millimeters',
'dm': 'decimeters', 'decimeter': 'decimeters', 'decimeters': 'decimeters',
'dam': 'decameters', 'decameter': 'decameters', 'decameters': 'decameters',
'hm': 'hectometers', 'hectometer': 'hectometers', 'hectometers': 'hectometers',
'km': 'kilometers', 'kilometer': 'kilometers', 'kilometers': 'kilometers',
'mi': 'miles', 'mile': 'miles', 'miles': 'miles',
'ft': 'feet', 'foot': 'feet', 'feet': 'feet',


    # Mass
    'kg': 'kilograms', 'kilogram': 'kilograms', 'kilograms': 'kilograms',
    'g': 'grams', 'gram': 'grams', 'grams': 'grams',
    'lb': 'pounds', 'lbs': 'pounds', 'pound': 'pounds', 'pounds': 'pounds',
    't': 'tonnes', 'ton': 'tonnes', 'tonne': 'tonnes', 'tonnes': 'tonnes',

    # Volume
    'l': 'liters', 'liter': 'liters', 'liters': 'liters',
    'ml': 'milliliters', 'milliliter': 'milliliters', 'milliliters': 'milliliters',
    'gal': 'gallons', 'gallon': 'gallons', 'gallons': 'gallons',

    # Temperature
    'c': 'celsius', 'celsius': 'celsius',
    'f': 'fahrenheit', 'fahrenheit': 'fahrenheit',
    'k': 'kelvin', 'kelvin': 'kelvin',

    # Time
    's': 'seconds', 'sec': 'seconds', 'second': 'seconds', 'seconds': 'seconds',
    'min': 'minutes', 'minute': 'minutes', 'minutes': 'minutes',
    'h': 'hours', 'hr': 'hours', 'hour': 'hours', 'hours': 'hours',
    'd': 'days', 'day': 'days',
}

# Angle conversion
def convert_angle(x):
    if angle_mode == 'degrees':
        return math.radians(x)
    elif angle_mode == 'gradians':
        return x * math.pi / 200
    else:
        return x

# Trigonometric functions with angle mode support
def sin(x): 
    return math.sin(convert_angle(x))
def cos(x): 
    return math.cos(convert_angle(x))
def tan(x): 
    return math.tan(convert_angle(x))

# Function and constant dictionary
functions = {
    'sin': sin,
    'cos': cos,
    'tan': tan,
    'sqrt': math.sqrt,
    'log': math.log,
    'log10': math.log10,
    'log2': math.log2,
    'ln': lambda x: math.log(x),
    'exp': math.exp,
    'pow': pow,
    'abs': abs,
    'round': round,
    'floor': math.floor,
    'ceil': math.ceil,
    'pi': math.pi,
    'e': math.e
}

# Unit converter
def convert_units(value, from_unit, *to_units):
    from_unit = unit_aliases.get(from_unit.lower(), from_unit.lower())
    to_units = [unit_aliases.get(u.lower(), u.lower()) for u in to_units]
    results = []

    for to_unit in to_units:
        if from_unit == "celsius":
            if to_unit == "fahrenheit":
                results.append((to_unit, value * 9 / 5 + 32))
            elif to_unit == "kelvin":
                results.append((to_unit, value + 273.15))
        elif from_unit == "fahrenheit":
            if to_unit == "celsius":
                results.append((to_unit, (value - 32) * 5 / 9))
            elif to_unit == "kelvin":
                results.append((to_unit, (value - 32) * 5 / 9 + 273.15))
        elif from_unit == "kelvin":
            if to_unit == "celsius":
                results.append((to_unit, value - 273.15))
            elif to_unit == "fahrenheit":
                results.append((to_unit, (value - 273.15) * 9 / 5 + 32))
        else:
            conversions = {
                # Metric Length Conversions
                'meters': {'millimeters': value * 1000, 'centimeters': value * 100, 'decimeters': value * 10, 'decameters': value / 10, 'hectometers': value / 100, 'kilometers': value / 1000},
                'millimeters': {'meters': value / 1000},
                'centimeters': {'meters': value / 100},
                'decimeters': {'meters': value / 10},
                'decameters': {'meters': value * 10},
                'hectometers': {'meters': value * 100},
                'kilometers': {'meters': value * 1000, 'miles': value / 1.60934},
                'miles': {'kilometers': value * 1.60934, 'meters': value * 1609.34},

                'kilograms': {'pounds': value * 2.20462},
                'pounds': {'kilograms': value / 2.20462},

                'seconds': {'minutes': value / 60, 'hours': value / 3600, 'days': value / 86400},
                'minutes': {'seconds': value * 60, 'hours': value / 60, 'days': value / 1440},
                'hours': {'minutes': value * 60, 'seconds': value * 3600, 'days': value / 24},
                'days': {'seconds': value * 86400, 'minutes': value * 1440, 'hours': value * 24},

                'degrees': {'radians': value * math.pi / 180, 'gradians': value * 10 / 9},
                'radians': {'degrees': value * 180 / math.pi, 'gradians': value * 200 / math.pi},
                'gradians': {'degrees': value * 0.9, 'radians': value * math.pi / 200}
            }

            if from_unit in conversions and to_unit in conversions[from_unit]:
                results.append((to_unit, conversions[from_unit][to_unit]))
            else:
                results.append((to_unit, "Conversion not supported"))

    return results

# History
history = []

# Evaluate mathematical expression
def evaluate_expression(expr):
    try:
        result = eval(expr, {"__builtins__": None}, {**functions})
        history.append((expr, result))
        return result
    except Exception as e:
        return f"Error: {e}"

# Show history
def show_history():
    print("---Calculation History---")
    if not history:
        print("No history yet.")
        return
    for idx, (expr, res) in enumerate(history):
        print(f"{idx + 1}: {expr} = {res}")
    print("--------------------------")

# Show available functions
def show_functions():
    print("\nAvailable functions and constants:")
    print(f"Current angle mode: {angle_mode} (use 'mode radians', 'mode degrees', or 'mode gradians' to change)")
    print("Trigonometric functions sin(x), cos(x), tan(x) use this angle mode.")
    print("Other functions:")
    print("sqrt(x), log(x, base), log10(x), log2(x), ln(x), exp(x), pow(x, y), abs(x), round(x), floor(x), ceil(x)")
    print("Constants: pi, e\n")

# Main loop
def main():
    global angle_mode
    print("🔢 Welcome to the Python Super Calculator!")
    print("Type 'history' to see previous calculations, 'functions' to list supported operations.")
    print("Use 'mode radians|degrees|gradians' to set angle mode.")
    print("Use 'convert <value> <unit> to <unit(s)>' to convert units.")
    print("Type 'quit' or 'exit' to leave.\n")

    while True:
        expr = input(">>> ").strip()

        if expr.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break
        elif expr.lower() == "history":
            show_history()
        elif expr.lower() == "functions":
            show_functions()
        elif expr.lower().startswith("mode "):
            new_mode = expr.lower().split()[1]
            if new_mode in ['radians', 'degrees', 'gradians']:
                angle_mode = new_mode
                print(f"Angle mode set to {angle_mode}")
            else:
                print("Invalid mode! Choose radians, degrees or gradians.")
        elif expr.lower().startswith("convert "):
            try:
                parts = expr.lower().split()
                value = float(parts[1])
                from_unit = parts[2]
                to_index = parts.index('to')
                to_units = [u for u in parts[to_index + 1:] if u != 'and']
                results = convert_units(value, from_unit, *to_units)
                for unit, res in results:
                    print(f"{value} {from_unit} = {res} {unit}")
            except Exception:
                print("Invalid format. Example: convert 5 kg to pounds and grams")
        elif expr == "":
            continue
        else:
            result = evaluate_expression(expr)
            print(f"= {result}")

if __name__ == "__main__":
    main()