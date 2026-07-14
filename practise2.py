#question 2
# a = str("name")
# b = str("Is")
# c = str("james")
# print(a,"**",b,"**",c)
#question 3
# a = float((input)("enetr a number:- "))
# print(f"{a:.2f}")
# question 4
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# print(a+b)
#question 5
# a = int(input("enetr a first number:- "))
# b = int(input("enter a secend number:- "))
# sum = a+b
# print(f"the sum of {a}&{b}={sum}")
#question 6
# name = input("tell me your name:- ")
# age = int(input("tell me your age:- "))
# print(f"hello {name} you are {age} year old")
# question 7
# a = int(input("enetr a first number:- "))
# b = int(input("enter a secend number:- "))
# c = int(input("enter a therd number:- "))
# if a>=b or a>=c  :
#     print("all are equal")
# elif a<=b or a<=c  :
#     print("any two age equal")
# else:
#     print("no one are equal")
# question 8
# a = int(input("enetr a first number:- "))
# b = int(input("enetr a secend number:- "))
# if a>=b :
#     print("greates")
# else:
#     print("no greates")
# question 9
# a = input("tell me your gender  ")
# if a :
#     print(f"good morning {a}")
#question 10
# gender = input("tell me your gender:- ")
# if gender == 'F' or gender == 'f':
#     print("good mornting")
# elif gender == 'M' or gender == 'm':
#     print("good morning mam")
# else:
#     print("good morning")
#question 11
# a = int(input("enetr a number:- "))
# if a%2==0:
#     print("even")
# else:
#     print("odd")
#question 12
# name = input("tell me your name  ")
# age = int(input("tell me your age"))
# if age>18:
#     print(f"hello{name},you age valid to voate")
# else:
#     print(f"sorry{name},you can't cast the vote ")
#question 13
# p = int(input("tell me the princepal: "))
# r = int(input("tell me the rate: "))
# t = int(input("tell me the time: "))
# ci = p*((1+r/100)**t-1)
# print(ci)
#question 14
# a = int(input("enter a yesr: "))
# if a%100==0 and a%400==0:
#     print("its a leap year")
# elif a%100!=0 or a%400==0:
#     print("its a leap yera")
# else:
#     print("its not a leap year")
#question 15 
# ch = str(input("alphabet"))
# if ch=="a" or ch=="e" or ch == "i" or ch == "o" or ch == "u":
#     print("vowel")
# else:
#     print("consonent")
# question 16
# a = int(input("enetr a number: "))
# for i in range(a):
#     print("hello world")
# question 17
# a = int(input("enetr a number"))
# for i in range(1,a+1):
#     print(i)
# question 18
# a = int(input("tell me the number: "))
# for i in range(a,0,-1):
#     print(i)
# question 19
# a = int(input("enetr a number: "))
# for i in range(1,11,1):
#     print(f"{a} x{i} ={a*i}")
# question 20
# a = int(input("enter a first number: "))
# sum = 0 
# for i in range(a):
#     sum += i
# print(sum)
# question 21
# a = int(input("enetr a factorial number: "))
# fact = 1
# for i in range(1,a+1):
#     fact =fact*i
# print(fact)
# question 22
# a = int(input("enter a even number: "))
# even = 0
# odd = 0
# for i in (a,a+1):
#     if i%2==0:
#         even+=i
#         print("even")
#         break
#     else:
#         odd+=i
#         print("odd")
# print(f"even sum is {even} and odd sum is {odd}")
# question 23
# a = int(input("enetr a number: "))
# if a %3==0 or a%5==0:
#     print("divisible by both")
# elif a%3==0 :
#     print("divisible by 3 not for 5")
# elif a%5==0 :
#     print("divisible by 5 not 3")
# else:
#     print("not divisible")
# question 24
# a = int(input("enetra number: "))
# sum = 0 
# for i in range(1,a+1):
#     if a %i == 0 :
#         print(f"fectoril{i}")
#     else:
#         print(f"{i}not a fectorial")
# # question 25
# a = int(input("tell me the number: "))
# sum = 0
# for i in range(1,a):
#     if a%i==0 :
#         sum += 1
# print(f"sum of vectorial {sum}")
# question 26
# a = int(input("tell me a number: "))
# sum = 0 
# for i in range(1,a):
#     if a%i==0:
#         sum+=i
# if sum == a:
#     print("its a perfect number")
# else:
#     print("its not a perfect number")
# question 27
# a = input("enetr a number: ")
# for digit in a:
#     print(digit)
# question 28
# a = int(input("enetr a number: "))
# sum = 0 
# for i in range(2,(a//2),+1):
#     if a%i==0:
#         print("your number is not prime")
#         break
#     else:
#         print("your number is  prime ")
# question 29
# a = int(input("enter a number: "))
# rev = 0 
# while a!=0:
#     rev = rev*10+a%10
#     a = a//10
# print(rev)
# question 30
# a = int(input("enetr a number: "))
# if str(a)==str(a)[::-1]:
#     print(f"number {a}its a pallindronr")
# else:
#     print(f"number {a} is not a pallindronr")
# question 31
# s = "shery"
# print(s[::-1])
# print(f"{len(s)}")
# print(f"{s.upper()}")
# print(f"{s.lower()}")
# question 32
# a = "sNeHa"
# upper = ""
# lower = ""
# for i in a:
#     if i.islower():
#         lower = lower+i
#     elif i.isupper():
#         upper = upper+i
# print(lower+upper)
# question 33
# str1 = "p@ghj%yg*6r792nnb@fuhe"
# alpha = 0
# digit = 0
# spacel = 0
# for i in str1:
#     if i.isalpha():
#         alpha = alpha+1
#     elif i.isdigit():
#         digit = digit+1
#     else:
#         spacel = spacel+1
# print(f"{alpha}")
# print(f"{digit}")
# print(f"{spacel}")
# print(f"total {len(str1)}")
# question 34
# str1 = "hello"
# str2 = "hello"
# if len(str1)==len(str2):
#     for i in range(len(str1)):
#         if str1[i]!=str2[i]:
#             print("string are not same")
#             break
#         else:
#             print("strint are same")
#     else:
#         print("both sting are same if not a same lenth")
# question 35
# def countvowels():
#     s = input("enetr a sting")
#     vowels = "aeiouAEIOU"
#     count = 0 
#     for i in s:
#         if i in vowels:
#             count +=1
#     return(f"vuwels{count}")
# print(countvowels())
# question 36
# s= "hello"
# rev = ""
# for i in s[::-1]:
#     rev = rev+i
# print(rev)
# question 37
# def pallindrome(s):
#     s = input("tell me your name:- ")
#     rev = s
#     for i in s[::-1]:
#         if s == rev:
#             print("its pallindrome")
#         else:
#             print("not a pallindrome")
# pallindrome("mam")
# question 40
# a = [1,2,-3,4,5,-8,3,5]
# l = []
# for i in a:
#     if i>=0:
#         print(i)
# for i in a:
#     if i<0:
#         print(i)
# question 42
# n = int(input("enter the size of list "))
# l = []
# sum = 0 
# for i in range(n):
#     inputs = int(input(f"enetr the element at index "))
#     sum += inputs 
#     l.append(input)
# print(l)
# print(sum)
# question 44
# a = [12,43,76,94,35,74,65,82]
# largest = a[0]
# index = 0
# for i in range(1,len(a)):
#     if a[i] > largest:
#         largest = a[i]
#         index = i
# print(f"largest element{largest} at index{index}")
# question 45
# a = [2,96,69,77,145,20]
# largest_index = a[0]
# largest = a[0]
# s_largest  = a[0]
# secend_largest_index = a[0]
# for i in range(len(a)):
#     if a[i] > largest:
#         s_largest = largest
#         largest = a[i]
#         secend_largest_index = largest_index
#         largest_index = i
#     elif a[i] > s_largest:
#         secend_largest_index = largest_index
#         s_largest = a[i]
# print(largest,largest_index)
# print(s_largest,secend_largest_index)
# qustion 46 
# l = [2,4,3,5,8,46,76,2]
# smoll_index =l[0]
# smoll = 34
# s_smoll = 34
# secend_smoll_index = l[0]
# for i in range(len(l)):
#     if l[i] > smoll:
#         s_largest = smoll 
#         smoll = l[i]
#         secend_smoll_index = smoll_index
#         smoll_index = i
#     elif l[i] > s_smoll:
#         secend_smoll_index = smoll_index
#         s_smoll = l[i]
# print(smoll,smoll_index)
# print(s_smoll,secend_smoll_index)
# question 47
# l = [1,2,3,4,5,6,7]
# for i in range(len(l)-1):
#     if l[i] > l[i+1]:
#         print("your list is not shorted")
#         break
#     else:
#         print("your list is shorted")
# question 48
# l = [1,54,3,64,45,23]
# for i in range(len(l)//2):
#     if l[i] != l[len(l)-1-i]:
#         print("list is not a pallindromic")
# else:
#     print("list is pallindromic")
