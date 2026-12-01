target_ip = "192.20.121.30"
open_ports = (21, 40, 72)
vulnerable = True
print(f"IP-address is {target_ip} and type: ", type(target_ip), f" and has port {open_ports} and type ", type(open_ports), f"and vulnerablitity is {vulnerable} and type ", type(vulnerable))
print("--------")
scanned_hosts = 50
found_vulnerable = 8
sårbara_maskiner = found_vulnerable/scanned_hosts * 100

jämför = sårbara_maskiner > 10

print(f"antal sårbara maskiner är {sårbara_maskiner} och är det större än 10: {jämför}")
print("--------")
log = "2025-11-13 12:55:21 - LOGIN FAILED - user=root"
datum = log[0:10]
time = log[11:19]
status = log[22:34]
user = log[37:]
print(f"{datum} {time} {status} {user}")
print(log[::-1])
print("--------")
# password checker
username = ""
password = ""
login_attempts = 0
while login_attempts < 5:
    username = input("write your username: ")
    password = input("password: ")
    if username == "":
        print("your username need to have letters")
    elif len(password) < 8:
        print("too short of password")
    else:
        print("login success")
        break
    login_attempts += 1

if login_attempts >= 5:
    print("5 attempts failed, your got blocket")
print(f"amount of login attempts was {login_attempts}")
        
