# 0 1 1 2 3 5 8 13 21 34 55 89 144 233
length = 20
a = 0
b = 1
print(a,b,end=" ")
for i in range(length):
    c  = a+b
    print(c,end=" ")
    a = b
    b = c