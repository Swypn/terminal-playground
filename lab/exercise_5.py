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

