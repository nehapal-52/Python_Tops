number = 155
st = ""
# while number !=0:
#     rem = number%2
#     st = str(rem)+st
#     number//=2
# print(st)


sum = 0
m = 1
while number !=0:
    rem = number%2
    sum+=(rem*m)
    number//=2
    m*=10
print(sum)