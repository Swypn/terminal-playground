import pyfiglet
from colorama import Fore

def calculate(operation, *numbers):
    result = 0
    first = True
    if operation == "*":
        result = 1
        for number in numbers:
            result *= int(number)
        print(f"{result}")
    elif operation == "-":
        for number in numbers:
            if first:
                result += int(number)
                first = False
            else:  
                result -= int(number)
        print(f"{result}")
    elif operation == "+":
        for number in numbers:
            result += int(number)
        print(f"{result}")
    elif operation == "/":
        for number in numbers:
            if first:
                result += int(number)
                first = False
            else:
                result /= int(number)
        print(f"{result}")
    else:
        print("forgate operation")
def exercise_1():
    # calculate
    number_list = []
    choice_numbers = input("Skriv numbers: ")
    choice_numbers = choice_numbers.replace(",", " ")
    choice_numbers = choice_numbers.split()
    for n in choice_numbers:
        if not n.isdigit():
            print(f"Wrong number: {n}")
        else:
            number_list.append(int(n))
    print(f"{number_list}")
    choice_operation = input("skriv operation: ")
    print(f"operation: {choice_operation}")
    calculate(choice_operation, *number_list)
    print("-----------")

def exercise_2():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(numbers)
    limit   = 10
    squared = list(map(lambda x: x ** 2, numbers))
    print(squared)
    filtered = list(filter(lambda x: x > limit, squared))
    print(filtered)

def exercise_3():
    text = pyfiglet.figlet_format("War never changes")
    print(Fore.GREEN + text)

exercise_3()
