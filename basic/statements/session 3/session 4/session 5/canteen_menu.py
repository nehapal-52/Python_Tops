# TAsk 1. List of 8 dishes
dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Pav Bhaji",
    "Veg Burger",
    "Cheese Pizza",
    "Samosa",
    "Manchurian",
    "French Fries"
]

print("====== COLLEGE CANTEEN MENU ======")

count = 0

for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)


# Task 2. List of prices
prices = [40, 60, 50, 80, 100, 20, 90, 45]

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("\n====== PRICE DETAILS ======")
print("Total price: ₹" + str(total))
print("Dishes above ₹60: " + str(costly_count))


# TAsk 3. Weekly offer slip
print("\n====== WEEKLY OFFERS ======")

for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": ₹" + str(discount) + " off")


# Task 4. Count vowels and spaces
board_name = "Sunshine College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:

    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("\n====== CANTEEN BOARD ======")
print("Board Name: " + board_name)
print("Total vowels: " + str(vowel_count))
print("Total spaces: " + str(space_count))
