# sets (a. c = set()# stype conversion) #empty set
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

# tuple
# 1 tuple are orderd
# 2 can have duplicacy
# 3 are heterogenous
# are immutable
# t = () # empty tuple
# t = (1,2,3,4)
# direct loop
# for i in t :
#     print(i)
# for i in range(len(t)):
#     print(i,t[i])
# for index , value in enumerate(t):
#     print(index,value)
# t = (1,2,3,4)
# print(t[1])
# print(t[1:4])
# method of tuple
# 1 count()
# 2 index()
# t = (1,2,2,3,3,4,4,4,6)
# print(t.count(3))
# print(t.index(2)) # first occurence 2 
# t = (1,2,2,3,3,4,4,4,6) 
# print(3 in t ) # membership operator
# tuple unpacking
# t = (1,2,3,4,5,6)
# a,b,c,e,f,d = t # unpacking
# print(a)
# print(b)
# print(c)
# print(d)
# print(e)
# print(f)
# a = 1,2,3 # this is paking
# star expression (*)
# t = (1,2,3,4,5)
# a,*b = t
# print(a*b)# middle value extraction
# a,*b,c = t
# print(a*b,c)
# t = (1,2,3,4,5)
# a,*_,c = t
# print(a)
# print(b)
# print(c)
# t1 = (1,2,3,4)# merge two tuple
# t2 = (5,6,7,8)
# print(t1+t2)