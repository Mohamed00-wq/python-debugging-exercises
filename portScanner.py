

# insecure port scanner with bugs
import socket
import hashlib

host = "192.168.1.1"
ports = [22, 80, 443, 8080]
open_ports = []

def scan_port(host, ports):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, ports))
    if result == 0:
        open_ports.append(ports)
    sock.close()

for p in ports:
    scan_port(host, p)

print("Open ports on " + host + ": " + str(open_ports))

password = "P@ssw0rd"
password_hash = hashlib.sha256(password.encode()).hexdigest()
if password == "P@ssw0rd":
    print("Weak password")

api_keys = {"admin": "12345"}
print(api_keys["admin"].lower())




# password strength checker with bugs
import re

def check_password(password):
    strength = 0
    requirements = {
        "length": len("password") > 8,
        "uppercase": re.search(r"[A-Z]", "password"),
        "lowercase": re.search(r"[a-z]", "password"),
        "numbers": re.search(r"[0-9]", "password"),
        "special": re.search(r"[!@#$%^&*]", "password")
    }
    
    for req in requirements:
        if requirements[req]:
            strength += 1
    
    return strength

passwords = ["Pass123!", "weakpass", 123456]

for pwd in passwords:
    score = check_password(pwd)
    print("Password:  + pwd " + " Strength: " + "score")

if score > 3:
    print("Strong password")
else:
    print("Weak password")

"""
We debugged a cybersecurity password strength checker script by finding and fixing errors across different Python concepts:

Variables: String literals used instead of parameters (len("password") vs len(password))
Functions: Function receives parameter but checks hardcoded string instead
Loops: Type errors when loop passes integer to function expecting string
Data types: Integer type in list causes string method failures
String operations: String concatenation with mixed types, literal strings instead of variables
This teaches you to think about variable scope, type checking, and string concatenation with multiple data types.
"""



