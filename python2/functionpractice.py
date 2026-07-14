# question 1
# def prime(n):
#     if n %2==0:
#         return True
#     else:
#         return False
# a = int(input("enter a number: "))
# if a %2 ==0:
#     print("number is prime")
# else:
#      print("number is not a prime number"
# question 2 
# def sumnumber(n):
#     return n*(n+1)//2
# print(sumnumber(5))
# question 3
# def count_vowels(text):
#     vowels = "aeiouAEIOU"
#     count = 0
#     for char in text:
#         if char in vowels:
#             count += 1
#     return count
# word = ("sneha")
# print(f"number of vowels",count_vowels(word))
# question 4 
# def fibonacci(n):
#     a,b = 0,1
#     for i in range(n):
#         print(a)
#         a,b = b,a+b
# n = 6
# fibonacci(n)
# question 5 
# def largest_Index(i):
#     l = [10,20,4,45,99]
#     largest = l[0]
#     Index = 0
#     for i in range(1,len(l)):
#         if l[i]>largest:
#             largest = l[i]
#             Index = i
#     return largest,Index
# print(F"largest element{largest_Index} in index {largest_Index}")

    


#question 1
# a = int(input("enter a number: "))
# for i in range(a):
#     print("hello word")
# question 2
# a = int(input("enetr a number: "))
# for i in range(1,a+1):
#         print(i)
#question 3
# a = int(input("eneyte a number: "))
# for i in range(a,0,-1):
#     print(i)
# question 4
# a = int(input("enetr a number: "))
# for i in range(1,11,1):
#     print(f"{a} x {i} = {a*i}")
#question 5
# a = int(input("enter a number: "))
# sum = 0
# for i in range(a):
#     sum += i
# print(sum)
# question 6 
# a = 
# question 7
# a = int(input("enetr a number: "))
# even = 0 
# odd = 0
# for i in range(a,a+1):
#     if i%2==0:
#         even += i
#         print('even')
#     else:
#         odd +=i
#         print("odd")
# question 8
# a = int(input("enetr a number: "))
# if a%3==0 or a%5==0:
#     print("its divisible by both ")
# elif a%3==0:
#     print("its divisible by 3 but not 5")
# elif a%5==0:
#     print("its divisible by 5 but not a 3")
# else:
#     print("both are not divisible")    
# question 9
# a  = int(input("enetr a number: "))
# sum = 0 
# for i in range(1,a+1):
#     if a%i==0:
#         print(f"fectoriyal{i}")
#     else:
#         print(f"not a fectoriyal{i}")
# question 10
# a = int(input("enetr a number: "))
# sum = 0
# for i in range(1,a):
#     if a%i==0:
#         sum += i
# print(f"sum of fectoriyal {sum}")
# question 11
# a = int(input("enetr a number: "))
# sum = 0 
# for i in range(1,a):
#     if a%i==0:
#         sum += i
# if sum == a:
#     print(f"perfect number:{sum}")
# else:
#     print(f"not a perfect number:{sum}")
# question 12
# a = input("enter a digit: ")
# for digit in a:
#     print(digit)
# question 13
# a = int(input("enetr a number: "))
# for i in range(2,a//2+1):
#     if a%i==0:
#         print("not a prime number")
#         break
#     else:
#         print("its a prime number")
# question 14
# a = int(input("eneter a number: "))
# rev = 0
# while a!=0:
#     rev = rev*10+a%10
#     a = a//10
# print(rev)
# question 15
# a = int(input("enetr a number: "))
# if str(a)==str(a)[::-1]:
#     print(f"number {a} is pallindron")
# else:
#     print(f"number {a} is not a pallindron")