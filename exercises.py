calculate_area_triangle = lambda base, width: (base * width) / 2

print("Exercise 1:", calculate_area_triangle(10, 5))


def apply_discount(price, discount):
    return price * (1 - discount / 100)


print("Exercise 2:", apply_discount(100, 25))


def convert_temperature(temp, scale):

    if scale == "C":
        temp = (temp * 1.8) + 32
    elif scale == "F":
        temp = (temp - 32) * 5 / 9
    return temp


print("Exercise 3: Convert 0°C to Fahrenheit:", convert_temperature(0, "C"))
print("Exercise 3: Convert 32°F to Celsius:", convert_temperature(32, "F"))


def sum_to(num):
    total = 0
    for n in range(1, num + 1):
        total += n

    return total


print("Exercise 4:", sum_to(6))


def largest(num1, num2, num3):

    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num3 and num2 >= num1:
        return num2
    elif num3 >= num1 and num3 >= num2:
        return num3
    else:
        return "error"


print("Exercise 5:", largest(1, 2, 3))


def calculate_tip(tipPerc, bill):
    return bill * tipPerc / 100


print("Exercise 6:", calculate_tip(50, 20))


def product(*args):
    total = 1
    for n in args:
        total *= n
    return total


print("Exercise 7:", product(2, 5, 5))


def basic_calculator(num1, num2, operation):
    if operation == "add":
        return num1 + num2

    elif operation == "subtract":
        return num1 - num2

    elif operation == "multiply":
        return num1 * num2

    elif operation == "divide":
        return num1 / num2

    else:
        return "Invalid operation"


print("Exercise 8:", basic_calculator(10, 5, "subtract"))
