import json


def greet(name):
    """Greet a user."""
    return f"Hello, {name}!"


def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    sum = 0
    for n in numbers:
        sum += n
    return sum / len(numbers)


def parse_json_file(filename):
    """Parse a JSON file."""
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except ValueError:
        return None


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    print(greet("Corey"))
    print(calculate_average(numbers))
    print(parse_json_file("data.json"))
