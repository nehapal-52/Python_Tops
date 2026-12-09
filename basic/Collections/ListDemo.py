# l =[10,20,30,40,45,40,"Diya",56,37,True]
# print(l)   
# print(len(l))
# print(type(l))
# k = list((10,20,30))
# print(k)


#Access List
# k = [10,20,30,40,50,60,70,80,90]
# print(k[1])
# print(k[2:])
# print(k[:5])
# print(k[2:7])
# print(k[2:8:2])
# print(k[-1])
# print(k[-4:-1])
# print(k[::-1])


# List Method:
# Change List
# thislist = ["Apple","Banana","Cherry","Orange","Kiwi","Mango"]
# thislist[1] = "Guava"  -(Replace is used to replace the content of a specific index)
# thislist[1:3] = ["Guava","Pineapple","Grapes"]
# thislist.insert(1,"Guava")  -(Insert is used to add a element at a specific position without removing any element)
# thislist.append("Pineapple")   -(Append is used to add a element at the end of the list)
# print(thislist)


#Extend List
# a = [10,20,30]
# b = [40,50,60]
# a.extend(b)
# print(a)     -(Extend is used to add a element in the  same list)

#Remove List
# thislist = ["Apple","Banana","Cherry","Orange","Kiwi","Mango"]
# thislist.remove("Kiwi")
# print(thislist)
# thislist.pop()  -(Removes and returns the element at the specified index. By default, it removes the last element)
# print(thislist)

# thislist.clear()
# del thislist
# print(thislist)

#Loop List
# sub = ["java","python","php","android","node"]

# for i in sub:
#     print(i)

# for i in range(len(sub)):
#     print(sub[i])

# i=0
# while i<len(sub):
#     print(sub[i])
#     i+=1


#List Comprehension
# sub = ["java","python","php","android","node","php1"]
# k = []
# for i in sub:
#     if i.startswith("p"):
#         k.append(i)
# print(k)

# k = [i for i in sub if i.startswith("p")]
# k = [i for i in sub if 'a' in i]
# print(k)


#sort list
# l = [10,50,64,40,87,12,35,65]
# l.sort()
# l.sort(reverse=True)
# l.reverse()
# k = sorted(l)
# print(k)


#copy
# a = [10,20,30,40]
# b = a

# b = list(a)
# b = a.copy()
# b.append(1000)

# print(a)
# print(b)


# a = [10,20,30]
# b = [40,50,36]
# c = a+b
# print(c)


l =[10,45,65,89,454,65,41,45]
# print(min(l))
# print(max(l))
# print(l.count(45))
print(l.index(65))