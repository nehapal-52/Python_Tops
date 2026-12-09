#Task 1:
shelf = ["Python","Java","C","PHP","HTML","CSS","Python Basics"]

while True:
    print("\n1. Show shelf")
    print("2. Issue a book")
    print("3. Add book")
    print("4. Remove last title")
    print("5. Sort shelf")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Books:",shelf)
    elif choice == 2:
        title = input("Enter book name: ")

        if title in shelf:
            shelf.remove(title)
            print("Book issued successfully")
        else:
            print("Book not found")


    #Task 2:
    elif choice == 3:
        title = input("Enter book name: ")
        position = int(input("Enter position: "))

        if position == 0:
            shelf.insert(0, title)
        else:
            shelf.append(title)

        print("Updated shelf:", shelf)


    #Task 3:
    elif choice == 4:
        if len(shelf) > 0:
            book = shelf.pop()
            print("Removed book:", book)
        else:
            print("Shelf is empty")


    #Task 4:
    elif choice == 5:
        print("Z to A:", sorted(shelf, reverse=True))

        shelf.sort()
        print("A to Z:", shelf)

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")



