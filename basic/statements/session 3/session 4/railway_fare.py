# Task 1 Taking input
distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")
age = int(input("Enter passenger age: "))

# Task 2 Validating distance and age
if distance <= 0:
    print("Error: Distance must be greater than 0.")

elif distance > 3000:
    print("Error: Distance cannot be more than 3000 km.")

elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120.")

else:

    # Task 3 Sleeper Class
    if travel_class == "SL":
        base_fare = distance * 0.80
        concession = 0

        if age >= 60:
            concession = base_fare * 40 / 100

        elif age < 12:
            concession = base_fare * 50 / 100

        final_fare = base_fare - concession

    # AC 3 Tier
    elif travel_class == "3A":
        base_fare = distance * 2.10
        concession = 0
        final_fare = base_fare

    # AC 2 Tier
    elif travel_class == "2A":
        base_fare = distance * 3.00
        concession = 0
        final_fare = base_fare

    else:
        print("Error: Invalid travel class.")

        base_fare = 0
        concession = 0
        final_fare = 0

    # TAsk 4 Printing Ticket
    if travel_class == "SL" or travel_class == "3A" or travel_class == "2A":

        print("\n========== RAILWAY TICKET ==========")
        print("Travel Class:\t" + travel_class)
        print("Distance:\t" + str(distance) + " km")
        print("Passenger Age:\t" + str(age))
        print("-----------------------------------")
        print("Base Fare:\t₹" + str(base_fare))
        print("Concession:\t₹" + str(concession))
        print("Final Fare:\t₹" + str(final_fare))
        print("===================================")