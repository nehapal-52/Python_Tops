# for, while

# for i in range(10):
#     print(i)
    
# for i in range(5,10):
#     print(i)

# for i in range(1,10,3):
#     print(i)

# for i in range(10,1,-2):
#     print(i)


# i = 10
# while i<20:
#     print(i)
#     i+=1


k=1
while k==1:
    a = int(input("Enter number : "))
    b = int(input("Enter number : "))
    c = input("enter Choice [+,/,*,/]  :")
    match(c):
        case '+':
            print(f"addtion is : {a+b}")
        case '-':
            print(f"Substraciton is : {a-b}")
        case '*':
            print(f"Multiplication is : {a*b}")
        case '/':
            print(f"division is : {a/b}")
        case '_':
            print("Invalid choice")
    k = int(input("Do you want to continue ? press 1  else press 0 for Exit :"))
            