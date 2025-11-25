from dotenv import load_dotenv

load_dotenv()


ABSOLUTE_ZERO_C = -273.15
def convert_celsius_to_fahrenheit(celsius: float) -> float:
    """
    This function convert a celsius degree to fahrenheit degree
    
    Args:
        celsius: float: Temperature in Celsius.
        
    Returns:
        float: Temperature in Fahrenheit.

    Raises:
        ValueError: If temperature is below absolute zero.
    """
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError(f"Temperature cannot be below absolute zero ({ABSOLUTE_ZERO_C}°C)")
    
    fahrenheit = (celsius * (9/5)) + 32

    return fahrenheit


if __name__ == '__main__':
    try:
        input_degree = 18
        result = convert_celsius_to_fahrenheit(input_degree)

        print(f"{input_degree}°C is equal to {result:.2f}°F")
        print(f"-10°C is equal to {convert_celsius_to_fahrenheit(-10):.2f}°F")
    except ValueError as e:
        print(f"Error: {e}")

