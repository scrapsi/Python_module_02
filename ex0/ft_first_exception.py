def input_temperature(temp_str) -> int:
    i = 0
    sign = 1
    result = 0
    if (temp_str[0] == "-" or temp_str[0] == "+"):
        if(temp_str[0] == "-"):
            sign = -sign
    i += 1
    while(temp_str[i] >= "0" and temp_str[i] <= "9"):
        result += result * 10 + int(temp_str[i])
        i += 1
    return(result * sign)

print(f"{input_temperature("10")}")

if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    print(f"Input data is '{input_temperature("25")}'")
    print(f"Temperature is now {input_temperature("25")}°C")
    print(f"Input data is 'abc'")
    print()
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!
