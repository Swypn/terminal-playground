import os
# FizzBuzz
i = 0
while i <= 100:
    if not i == 0:
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i} FizzBuzz")
        elif i % 3 == 0:
            print(f"{i} Fizz")
        elif i % 5 == 0:
            print(f"{i} Buzz")
    i += 1
print("--------")
with open("log.txt") as file:
    for line in file:
        if "Failed" in line and "login" == line and "attempt" == line:
            print(line)
print("--------")
# Lista över användare och deras lösenord
user_credentials = {"user1": "Welcome123", "user2": "qwerty!", "user3": "Password2025"}
# Lista med lösenord som ska testas
password_list = ["123456", "password", "Welcome123", "letmein", "Password2025"]
# Börja här
with open("passwordTextList.text", "w") as file:
    for i in user_credentials:
        for j in password_list:
            if user_credentials[i] == j:
                print(f"{i}: {j} -> Succeed")
                file.write(f"{i}: {j} -> Succeed \n")
            else:
                print(f"{i}: {j} -> Failed")
                file.write(f"{i}: {j} -> Failed \n")
print("--------")
with open("ip_addresses.txt", "w") as file:
    for ip in file:
        os.system(f"ping -n 1 {ip} > NUL 2>&1")
        
