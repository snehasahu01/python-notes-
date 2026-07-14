# list 
# 1 = can have multiple data type (int,float,str)
# l = [1,2,3,4,5]
# l[3] = 10
# print(l)
# direact loop
# l =[1,2,3,4,5]
# print(l[1:4:1])
# age = 12 globle vareabal function ke bahar hota h abhi vo globle vareable ho ga 
# for i in range i is a local vareable function ke under hoga tabhi vo local vareable ho ga 
# values print karvana ho to lenth likhte ha  
# index print karvana h to range likhna pade ga {print(i,l[i])} isme index or value dono print ho ge 
# marhod in list
# 1 append() # me ek bar me ek value ko add kar sakte h 
# 2. extend()# me multipal value ko add kar sakte ho eg:-{l.extend(l1)}
# 3. insert()# me ispesepic list me add kar sakte ho eg:-{l.insert(2,100)}
# 4. pop() # me ap se index magta h  or use hata deta h or agar ni do ge to vo last index ko hata de ga  
# 5. remove()# me ap value magta h  or use hata deta h or agar ni do ge to vo last value hata de ga eg:-{l.remove(5)}
# 6. cleaar() #me sab hata deta h eg:-{l.clear(l)}
# rotate a list by k elements 
# l = [10,20,30,40,50]
# k = 2
# for i in range(k):
#     last = l[len(l)-1]
#     for j in range(len(l)-1,0,-1):
#         l[j] = l[j-1]
#     l[0] = last 
# # print(l)  

# function
# def (define)
# def greet(gender): #parameter
#     print(f"hello {gender}")
# greet("sneha") # arrument
# return breck jesa react kare ga 
# return use karo ge to vo ek value jea react kre ga 
# def rotate_elements(l,k):
#     l = [10,20,30,40,50]
#     k = 2
#     for i in range(k):
#         last = l[len(l)-1]
#         for j in range(len(l)-1,0,-1):
#             l[j] = l[j-1]
#         l[0] = last 
#     return l
# l = [10,20,30,40,50]
# k = 2
# print(rotate_elements(l,k))

