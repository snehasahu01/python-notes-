# user define fumction
# def greeting(): # defining 
#     print("hello  good morning")
# greeting() # calling

# parameter and argument
# def adding(a,b):
#     print(a+b) 
# adding(10,20)    

# def palindrome(n):
#     rev = 0 
#     copy = n
#     while n!=0:
#         rev = rev *10+n%10
#         n = n//10
#     if copy == rev:
#         print("palindrome")
#     else:
#         print("not a palindron")
# palindrome(121)
# palindrome(134) 
# palindrome(198891) 
# palindrome(451) 

# palindrome(1345)             

# # argument
# def argument(a,b):
#     print(a*b)
# argument(12,32)

# # default argument and key word 
# def info(a,b,c,d,e): # fixed position 
#     print(a,b,c,d,e) 
# info(12,34,e=67,c=12,d=23) # defult argument
# # if you give aa value usig defult argument you alwas have to give further value using defult arument

#  default parameters
# def info(name,age,id=None):
#     print("info recieed")
# info("sneha",24,id=476789)

# return vs print
# def hello ():
#     return"how are you "
# a=hello()
# print(a)

# def agechekar(n):
#     if n >=18:
#         return True
#     else:
#         return False
# age = int(input("tell me your age "))
# if agechekar(age):
#     print("you can vote")
# else:
#     print("you cannot vote")

# def number(n):
#     if n == 100:
#         return "donr"
#     print(n,end=" ")
#     number(n+2)
# number(1)

# def number(n):
#     if n == 100:
#         return "done"
#     number(n+3)
#     print(n,end=" ")

# number(3)



#  basek question and explaretion
# def add (a,b,c) #yaha a,b kya hai parameters 
# print(a+b+C)
# add (12,23,45)
# problem is what if hume hi ni pata ki kitne parameter hone wale hai to solution h ki : solution : using args
#  arge : *variable_name
# args values ko accept kate hai in the from tuple
# def add (*sneha):
#     print(type(a))
#     print(a)
# add(10,20,30,40) ye tuple from me jaye ga 
# def add(*sneha):
#     for i in sneha:
#         print(i)
# add(12,34,556,12,35)
# def (a,d) # a,b ko position perametar h  
# def polio (name,age,pin,contact):
#     print(name,age,pin,contact)
# polio(name="sneha",age=21,pin=12344,contact=123444444456) # esa keyword arguments bolte h 
# kwargs : keyword argument 
# denote : **variadle_name :> 
# kwargs : accepts krte ha sari values ko in the from of dictionary
# parametr woh :. Key
# argument woh : values 

# def polio(**variable):
#     print(type(variable))
#     print(variable)
# polio(name="sneha",age = 22 , school = "sjs" )

# def polio(**variable):
#     for i in variable:
#         print(f"parameter -> {i} and argument -> {variable[i]}")
# polio(name="sneha",age = 22 , school = "sjs" )
# lambda fumction -> jab ek function ek line ma aa jata h 
# lambda -> keyword  ek variable ko convert kiya function ma 
# a,b: a+b -> agr a and b variable ma kuch value aayege to hi a=b chale ga varna ni chale ga  
# def add(a,b):
#     print(a+b)
# add(12,34) 

# add = lambda a,b : a+b
# print(add(10,20))