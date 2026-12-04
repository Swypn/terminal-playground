incident_list = []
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

def add_incident(a):
    incident_list.append(a)

def remove_incident(a):
    incident_list.remove(a)

def show_incident_list():
    print("incident list:")
    for i in incident_list:
        print(f"- {i}")

def create_incident_text_file(a):
    with open(f"{a}", "w") as file:    
        for i in incident_list:
            file.write(f"- {i} \n")

while True:
    print("-------")
    print(f"1. (print a multiplikationtabell)")
    print(f"2. (mini-räknare)")
    print(f"3. (indicent hanterare)")
    print(f"4. (quit)")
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
        while True:
            print("--------")
            print("incident hanterare lista")
            print("1. (lägg till incident från lista)")
            print("2. (ta bort incident från lista))")
            print("3. (visa lista)")
            print("4. (spara listan i en textfil)")
            print("5. (quit)")
            val = int(input("skriv number här: "))
            if val == 1:
                name = input("skriv ner incident som du vill lägga till här: ")
                add_incident(name)
            elif val == 2:
                name = input("skriv ner incident som du vill ta bort här: ")
                remove_incident(name)
            elif val == 3:
                show_incident_list()
            elif val == 4:
                name = input("skriv ner textfilens namn här: ")
                create_incident_text_file(name)
            elif val == 5:
                print("quiting from incident hanteraren.")
                break
            else:
                print("write a number")
    elif val == 4:
        print("quiting from this process")
        print("have a great day!")
        break
    else: 
        print("Need to write a number")


