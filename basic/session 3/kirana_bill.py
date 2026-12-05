#Task 1
customer = input("Enter customer name: ")
item = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))
print("----------------------------------")

# Task 2 Calculate Amount
amount = quantity * price
gst = amount * 5 / 100
total = amount + gst

# Task 3 Print Bill
print("\n\t\"Neha Kirana Store\"")
print("\nCustomer Name:\t" + customer)
print("Item Name:\t" + item)
print("Quantity:\t" + str(quantity))
print("------------------------------")

print("\nAmount:\t\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(total))
print("-------------------------------")

# Task 4 Total in Whole Rupees
print("Whole Rupees:\t₹" + str(int(total)))
print("-----------------------------------")