def print_multiplikationtabell(number, maxvärde):
    count = 0
    tabell = []
    tabell.append(f"multiplikation tabell of {number}")
    isOnlyDigit = str(number).isdigit() and str(maxvärde).isdigit()
    if isOnlyDigit:
        while count <= maxvärde:
            result = count * number
            tabell.append(f"{count} * {number} = {result}")
            count += 1
        for i in tabell:
            print(i)
    else:
        print("Only digits should be send, no characters or have no blank space")

def addition(a, b):
    result = a + b
    return result

def multiplication(a, b):
    result = a * b
    return result

def subtract(a,b):
    result = a - b
    return result

def division(a,b):
    result = a/b
    return result

while True:
    print("-------")
    print(f"1. (print a multiplikationtabell)")
    print(f"2. (mini-räknare)")
    print(f"3. (quit)")
    val = int(input("skriv ett number: "))
    if val == 1:
        print("Skapa en multiplikationtabell med number och maxvärdet av tabellen")
        val = int(input("Vilket tal vill du få en multiplikationtabell från?: "))
        max = int(input("Vilket maxvärde vill du att multiplikationtabellen har: "))
        print_multiplikationtabell(val, max)
    elif val == 2:
        while True:
            print("--------")
            print("mini-räknare")
            print("räkna vad du vill")
            print("(+) addition,(-) subtraktion,(*) multiplikation,(/) division")
            operator = input("skriv vad operator du vill ha: ")
            tal1 = int(input("skriv första tal: "))
            tal2 = int(input("skriv andra tal: "))
            result = 0
            if operator == "*":
                result = multiplication(tal1,tal2)
                print(f"{tal1} {operator} {tal2} = {result} ")
                break
            elif operator == "+":
                result = addition(tal1,tal2)
                print(f"{tal1} {operator} {tal2} = {result} ")
                break
            elif operator == "-":
                result = subtract(tal1,tal2)
                print(f"{tal1} {operator} {tal2} = {result} ")
                break
            elif operator == "/":
                result = division(tal1, tal2)
                print(f"{tal1} {operator} {tal2} = {result} ")
                break
            else:
                print("ge korrekt operator")
    elif val == 3:
        print("quiting from this process")
        print("have a great day!")
        break
    else: 
        print("Need to write a number")

