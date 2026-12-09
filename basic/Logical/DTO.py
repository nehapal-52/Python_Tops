number=155
sum = 0
m = 1
while number !=0:
    rem = number%8
    sum+=(rem*m)
    number//=8
    m*=10
print(sum)