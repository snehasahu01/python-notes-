# question 1
# a = ("Name")
# b = ("**Is**")
# c = ("James")
# print((a),(b),(c))
# question 2
# a = 3.5
# b = 6.5
# print(a,b)
# question 3
# a = 9
# b = 7
# sum = (a+b)
# print(sum)
# question 4
# a = int(input("Enter a first  number :-"))
# b = int(input("Enter a secend  number :-"))
# sum = (a+b)
# print("the sum of:-",(sum))
# question 5
# a = str(input("what is ypur name:-"))
# b = int(input("What is your age:-"))
# print((a),"you are",(b),"years old")
# question 6
# a = int(input("Enetr a number:-"))
# b = int(input("Enetr a number:-"))
# c = int(input("Enetr a number:-"))
# if a==b and b==b:
#    print("All two are equal")
# elif a==b or b==c or a==c:
#     print("Any two are equal")
# else:
#     print("All are different")
# question 7
# a = int(input("enter a number;-"))
# b = int(input("Enter a number :-"))
# if a>b  :
#     print("a is greatest")
# elif b<a:
#     print("b is greatest")
# else:
#     print("both are equal")    
# question 10
# gender = str(input("What is your gender:-"))
# if gender == 'F' or gender == 'f':
#     print("Good morning sir")
# elif gender =='M' or gender == 'm':
#     print("Good morning maam")
# else:
#     print("Invalid input")    
# question 11
# a = int(input("enter a number:-"))
# if a%2 ==0:
#     print("your number is even")
# else:
#     print("your number is odd")    
# question 12
# name = input("tell me your name")
# age = int(input("tell me your age"))
# if age>=18:
#     print(f"hello {name} you are a valid voter")
# else:
#     print(f"hello {name} you are not a valid vote you can after{18-age} valid vote") 
# question 13
# p = float(input("tell me the number:- "))
# r = float(input("tell me tha rate:- "))
# t = float(input("tell me the time:- "))
# ci = p*((1+r/100)**t-1)
# print(ci)
# question 14
# year = int(input("tell me your year"))
# if year % 100 == 0 and year %400 == 0 :
#     print("year is leap year")
# elif year % 100 != 0 and year % 400 !=0:
#     print("year is a leap year")
# else:
#     print("its not a leap year") 
# question 15
# ch = input("plese tell your charater:- ")
# if ch == "a" or ch=="e"  or ch =="i" or ch == "o" or ch =="u":
#     print("its vowal")
# else:
#     print("consonent")
# qustion 31
# s = "shery"
# print(s[::-1])
# print(f"{len(s)}")
# print(f"{s.upper()}")
# print(f"{s.lower()}")
# question 32
# s = "ShEry"
# lower = ""
# upper = ""
# for i in s:
#     if i.islower():
#         lower = lower+i
#     elif i.isupper():
#         upper = upper + i
# print(lower + upper)
# qustion 33
# str1 = "p@#jhy234gvg$%^uhhuh1234htr"
# alpha = 0
# digit = 0
# special = 0
# for i in str1:
#     if i.isalpha():
#         alpha = alpha + 1
#     elif i.isdigit():
#         digit = digit + 1
#     else:
#         special=special + 1
# print(f"{alpha}")
# print(f"{digit}")
# print(f"{special}")
# # print(alpha+digit+special)
# print(f"total {len(str1)}")
# question 34
# str1 = "hello"
# str2 = "hello"
# if len(str1) == len(str2):
#     for i in range(len(str1)):
#         if str1[i] != str2[i]:
#             print("string are not same")
#             break
#     else:
#         print("strings are same")
# else:
#     print("both string are if not he same length ")
# question 35
# def countvowels():
#     s = input("enetr string: ") 
#     vowels = "aeiouAEIOU"
#     count = 0
#     for i in s:
#         if i in vowels:
#             count +=1
#     return(f"vowels {count}") 
# print(countvowels())
# quenstion36
# s = "tanishq"
# rev = ""
# for i in s[::-1]:
#     rev = rev+i
#     print(i)
# question 37
# def pailledrome(s):
#     # s = input("tell me a name")
#     rev = s  # rev = s[::-1]
#     for i in s[::-1]:
#         if s == rev:
#             print("parandron")
#         else:
#             print("not a parandron")
# pailledrome("mam")
# count number of vowels or consonant
# s = input("tell me a consonenet")
# vowels = 0
# consonant = 0
# for i in s:
#     if i in "aeiouAEIOU":
#         vowels += 1
#     else:
#         consonant += 1
# print(f"Total vowel are:{vowels}")
# print(f"Total consonants are:{consonant}") 