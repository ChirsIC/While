# password_simulator.py
print("=== Password Entry Simulator ===")

password = "Gela189"

attempt = 0
times=4

user_input = input("Enter your password: ")

while user_input != password and attempt <= 2:
    print("Incorrect password")
    print("Try again")
    print()
    times -= 1
    print(f"{times} attempts remaining")
    attempt += 1
    user_input = input("Enter your password: ")

print()
if user_input == password:
    print("Access Granted")
else:
    print("Access Denied")
