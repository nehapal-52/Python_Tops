# Task 1
password = input("Enter password: ")

print("Password length:",len(password))
print("First character:",password[0])
print("Last character:",password[-1])
print("Reverse password:",password[::-1])

# Task 2:
digits = 0
uppercase = 0
lowercase = 0
special = 0

for ch in password:
    if ch.isdigit():
        digits +=1
    elif ch.isupper():
        uppercase +=1
    elif ch.islower():
        lowercase +=1
    else:
        special +=1

    print("Digits:",digits)
    print("Upppercase:",uppercase)
    print("Lowercase:",lowercase)
    print("Special Characters:",special)

# Task 3:
if len(password) >= 8 and digits >= 1 and uppercase >= 1 and lowercase >= 1 and special >= 1:
    print("Password Strength: Strong")

elif len(password) >= 6 and digits >= 1 and (uppercase + lowercase) >= 1:
    print("Password Strength: Medium")

else:
    print("Password Strength: Weak")
 


# Task 4:
if len(password) >= 4:
    masked = password[:2] + "*" * (len(password)-4) + password[-2:]
else:
    masked = "*" * len(password)

print("Masked Password:", masked)
       


            