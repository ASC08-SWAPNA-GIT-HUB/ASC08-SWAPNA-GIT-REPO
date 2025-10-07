s = "hello world!"
print("original string",s)
print(s.upper())
print(s.replace("world","python"))
print(s.split(","))
a=10
b=3
print(a,b)
print(a+b)
print(a/b)
print(a//b)
print(a**b)
list=[1,2,3,4,5]
print(list)
list.append(6)
print(list)
list.remove(3)
print(list)
print(list[1:4])
print(sum(list))
squared = [x**2 for x in list]
print(squared)
unsorted = [3,1,4,2]
print(unsorted)
unsorted.sort()
print(unsorted)
unsorted.reverse()
print(unsorted)
print(list.index(4))
print(2 in list)
list_copy = list.copy()
list_copy.append(99)
print(list)
print(list_copy)