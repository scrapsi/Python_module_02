def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def ft_first_exception(temp_str: str) -> None:
    print("=== Garden Temperature ===")
    print()
    temperature = input_temperature(temp_str)
    print(f"Input data is '{temperature}'")
    print(f"Temperature is now {temperature}°C")
    print()
    print("Input data is 'abc'")
    try:
        temperature = input_temperature("abc")
        print(f"Temperature is now {temperature}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    ft_first_exception("-25")
