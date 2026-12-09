# number = 9
# flag = 0
# for i in range(2,number):
#     if number%i==0:
#         flag=1
#         break
# if flag==0:
#     print(f"{number} is prime")
# else:
#     print(f"{number} is not prime")    
    
    
#find prime number between 2 to 100

for number in range(2, 101):
    flag = 0

    for i in range(2, number):
        if number % i == 0:
            flag = 1
            break

    if flag == 0:
        print(number, end=" ")
