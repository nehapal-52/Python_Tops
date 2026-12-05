# Task 1. College Fest Visitor Counter

# count = 0

# name = input("Enter visitor name (type done to stop): ")

# while name != "done":
#     count = count + 1
#     name = input("Enter visitor name (type done to stop): ")

# print("\nTotal visitors entered:", count)

#Task 2
# Volunteer Code Check
# secret_code = "FEST26"
# attempts = 0
# unlocked = False

# while attempts < 3 and unlocked == False:

#     code = input("Enter volunteer code: ")
#     attempts = attempts + 1

#     if code == secret_code:
#         unlocked = True
#         print("Gate unlocked")

#     else:
#         print("Wrong code")

# if unlocked == False:
#     print("Locked after 3 wrong attempts")

# Visitor Counter
# if unlocked == True:

#     count = 0

#     name = input("Enter visitor name (type done to stop): ")

#     while name != "done":
#         count = count + 1
#         name = input("Enter visitor name (type done to stop): ")

#     print("Total visitors entered:", count)



#Task 3
#fix_infinite.py

# tokens = 5

# while tokens > 0:
#     print("Token left:", tokens)

# Fix Infinite Loop

#tokens = 5

# while tokens > 0:
#     print("Token left:", tokens)
#     tokens = tokens - 1

# print("All tokens used!")

 #Task 4        
#fest_banner.py
rows = int(input("Enter number of rows (1 to 8): "))

if rows >= 1 and rows <= 8:

    print("\nRight Angled Triangle:")

    i = 1

    while i <= rows:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i + 1

    print("\nInverted Star Triangle:")

    i = rows

    while i >= 1:
        j = 1

        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i - 1

else:
    print("Invalid input! Enter rows between 1 and 8.")