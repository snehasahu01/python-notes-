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