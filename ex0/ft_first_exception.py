def input_temperature(temp_str) -> int:
    i = 0
    sign = 1
    result = 0
    
    if (temp_str[i] == "-" or temp_str[i] == "+"):
        if(temp_str[i] == "-"):
            sign = -sign
        i = i + 1
    while(i < len(temp_str) and temp_str[i] >= "0" and temp_str[i] <= "9"):
        result = result * 10 + int(temp_str[i])
        i = i + 1
    return(result * sign)

if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    temperature = input_temperature("-25")
    print(f"Input data is '{temperature}'")
    print(f"Temperature is now {temperature}°C")
    print(f"Input data is 'abc'")
    print()
