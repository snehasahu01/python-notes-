#list 
# list = [](square brecet)
# a = 23
# b = 34
# c = 45
# for create a list you have to use square breackets([])
# l = [23,34,45]
# special power 
# 1 = hetrogeneous nature
# means it can store any kind of data type at once
# eg:- l = [12,"hello",12,56,True, print()]
# 2 = ordered
# every element in list has a designated position
# 3 = mutable nature
# youn can change anything inside the list at any point of time
# 4 = duplicates 
# you can store dupicate element inside list

# reading a list
# a= [12,45,654,878]
# print(a)
# print(a[2],a[-1])

# updating a list
# a = [10,34,53,64]
# a[-1]= 65
# print(a)

# delete a list
# a = [23,54,96,48,45]
# del a[-1]
# print(a)

# mathod 
# s = [1,2,3,4,5,6]
# s.append([4,5])
# print(s)  

# l = []
# for i in range(10,51,10):
#     l.append(i)
# print(l)   

# a = [1,2,5,6,7,8]
# a.insert(2,3)
# print(a) 

# a = [23,4,5,7,6,3]
# a.clear()
# print(a)

# a = [10,20,30,40]
# saved = a.pop(1) # remove index
# a.remove(30) #remove value
# print(a)

# a = [10,20,30]
# print(a.index(50))

# a = [12,20,30,40]
# a.reverse()
# print(a)

# a = [10,20,30,55,34,23,54]
# a.sort()
# print(a)

# question 1
# a = int(input(" how many element you wont: "))
# l = []
# for i in range(a):
#     z = int(input("tell your number: "))
#     l.append(z)
# print(l)

#question 2
# a = eval(input("tell your str"))
# print(a)

# question 3 
# a = [10,23,43,54,56,32,3]
# l = []
# for i in range(len(a)-1,-1,-1):
#     l.append(a[i])
# print(l)

# question 4 
# a = [12,34,54,23,54]
# z = len(a)-1
# for i in range(len(a)//2):
#     a[i],a[z] = a[z],a[i]
#     z = z-1
# print(a)

# question 40
# a = [2,-3,4,-5,6,-23]
# l =[]
# for i in a:
#     if i>=0:
#         print(i)
# for i in a:
#     if i<0 :
#         print(i)   
# bubble short 
# a = [56,12,89,23,56,90,13]
# for j in range(0,len(a)-1):
#     for i in range(0,len(a)-1-j):
#         if a[i] >a[i+1]:
#             a[i],a[i+1] = a[i+1],a[i]
# print(a)
# question 44
# a = [23,54,67,84.24,66,64,87,90,61]
# largest = a[0]
# index = 0
# for i in range(1,len(a)):
#     if a[i] > largest:
#         largest = a[i]
#         index = i
# print(f"largest element {largest} at index {index}")
# question 45
# l = [12,34,1,23,24,87,9,45]
# largest_index = l[0]
# largest = l[0]
# s_largest = l[0]
# second_largest_index = l[0]
# for i in range(len(l)):
#     if l[i] >largest:
#         s_largest = largest
#         largest = l[i]
#         second_lergest_index = largest_index
#         laarget_index = i
#     elif l[i] > s_largest:
#         second_largest_index = largest_index
#         s_largest = l[i]

# print(largest,largest_index)
# print(s_largest,second_largest_index)
# for finding smallest and s_smallest =>you will pick 
# question 46
# l = [12,34,1,23,24,87,9,45]
# smoll_index = l[0]
# smoll = 34
# s_smoll = 34
# second_smoll_index = l[0]
# for i in range(len(l)):
#     if l[i] < smoll:
#         s_smoll = smoll
#         smoll = l[i]
#         second_smoll_index = smoll_index
#         smoll_index = i
#     elif l[i] < s_smoll:
#         second_smoll_index = smoll_index
#         s_smoll = l[i]
# print(smoll,smoll_index)
# print(s_smoll,second_smoll_index)

# question 47
# l = [1,2,3,4,5,6]
# for i in range(len(l)-1):
#     if l[i]>l[i+1]:
#         print("your list is not shorted")
#         break
# else:
#     print("your list is shorted")

# question 48
# l = [2,3,15,15,3,2]
# for i in range(len(l)//2):
#     if l[i] != l[len(l)-1-i]:
#         print("list is not palilndrone")
# else:
#     print("list is paillndrone")

# question 42"
# n = int(input("enter the size of list"))
# l = []
# sum = 0o
# for i in range(n):
#     inputs = int(input(f"enter the element at index"))
#     sum += inputs
#     l.append(input)
# print(l)
# print(sum)
    
# lst = list(map(int,input("enter elemets: ").split()))
# print(lst)
# map (data_type,input)
# split(seperates all  the values and digit)
# list(coverts the value in the from of list data structire)

# rotate a list by k elements
# l = [1,2,3,4,5] # o//p = k = 2 
# k = 3
# for i in range(k): #i-> 0,1
#     last = l[-1] #last value 5
#     for j in range(len(l)-1,0,-1):
#         l[j]=l[j-1]
#     l[0] = last
# print(l)

# assign all the 0s at the end of the list
# l = [0,1,0,3,12]
# k = 0
# for i in range(len(l)): 
#     if l[i] != 0:
#         l[i], l[k] = l[k],l[i]
#         k = k+1
# print(l)   

# dictionary 
# create 
# d1 = {1:12,2:34,3:24,4:84}
# d1[4] = 40
# print(d1)
# eding 
# d1 = {1:12,2:34,3:24,4:84}
# d1[1] = 100
# print(d1)
# delet 
# di = {1:12,2:34,3:24,4:84}
# del di [1]
# print(di)
# mathod
# d1 = {1:10,2:20,3:30,4:40}
# print(dict.fromkeys([1,2,3,4,5],10))
# d1 = {1:10,2:20,3:30,4:40}
# print(d1.items())
# d1 = {1:10,2:20,3:30,4:40}
# print(d1.keys())
# d1 = {1:10,2:20,3:30,4:40}
# print(d1.pop(3))
# d1 = {1:10,2:20,3:30,4:40}
# print(d1.popitem())
# d1 = {1:10,2:20,3:30,4:40}
# print(d1.setdefault(4,40))
# print(d1)
# d1 = {1:10,2:20,3:30,4:40}
# d2= {5:50,6:60,7:70,8:80}
# d1.update(d2)
# print(d1)

# question 1 
# d1 = {1:10,2:20,3:30,4:40}
# d2= {5:50,6:60,7:70,8:80}
# for i in d2:
#     d1[i] = d2[i]
# print(d1)

# d1 = {1:10,2:20,3:30,4:40}
# d2= {4:50,6:60,7:70,8:80}
# for i in d2:
#     if i in d1.keys():
#         d1[i] = d1[i]+d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)

# question 2 kisi ek value count kar rah h 
# l = [1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,4]
# count = 0
# for i in l:
#     if i==2:
#         count = count+1
# print(count)
# a= [1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,4]
# d = {}
# for i in a:
#     if i in d.keys():
#         d[i] = d[i] + 1
#     else:
#         d[i] = 1
# print(f"frequescy of element are{d}")

# sets (a. c = set()# type conversion) #empty set
#  1 set are unorder (no indexing)
#  2 semi - mutable (can add , but cannot change or remove)
#  3 unique element ( no duplicate)
#  4 heterogeneous (can contain different data types)

# question 1
# s = {1,2,3,4,5,5,6}
# print(s) 
# mathad of set
# 1. add ( for adding single element/value)
# s = {1,2,3,}
# s.add(4)
# print(s)
# 2. update ( for adding multiple element/value)
# s = {1,2,3,4}
# s.update([7,8,9])
# print(s)
# 3. remove ( if value is not present we will get an error )
# s = {1,2,3,4}
# s.remove(2)
# print(s)
# 4. discatd 
# s = {1,2,3,4}
# s.discard(10)
# print(s)
# 5. pop
# s = {1,2,3,4}
# print(s.pop()) # remove first elelment from the set 
# 6. clear
# s = {1,2,3,4}
# s.clear() # remove all the element and give us an empty sets
# print(s)
#1. intersection
# s1 = {1,2,3,4}
# s2 = {2,3,4,5} 
# print(s1.intersection(s2))

# 2. union
# s1 = {1,2,3,4}
# s2 = {2,3,4,5} 
# print(s1.union(s2))

# 3. difference
# s1 = {1,2,3,4}
# s2 = {2,3,4,5} 
# print(s1.difference(s2))

# 4. symmetric difference
# s1 = {1,2,3,4}
# s2 = {2,3,4,5} 
# print(s1.symmetric_difference(s2))

# frozenset
# fs = {1,2,3,4,5}
# fs = frozenset (fs) # frozenset is a function
# print(fs)3

