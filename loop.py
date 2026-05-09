# for i in range(50,151,1):
#     print(i)
# for i in range(-12,10,1):
#     print(i)
# a = range(10,-11,1)
# for i in a:
#     print(i)
# for i in range(5,51,5):
#     print(i)
# a = int(input("enter a number"))
# for i in range (a,a*10+1,a):
#     print(i)
# # print(a*i)
# for i in range(100):
#     print("hello world")
# a = int(input("n:-"))
# for i in range(1,a+1):
#     print(i)
# a = int(input("enter a number: "))
# for i in range(20,0,-1):
#     print(i)
# table 
# a = int(input("enetr a number:- "))
# for i in range(1,11,1):
#     print(f"{a} x {i} = {a*i}")
# a = int(input("enetr a number:- "))
# sum = 0
# for i in range(a):
#     sum += i
# print(sum)
# for i in range(1,a+1):
#     a = a+i
# print(a)
# a = int(input("enetr a number:- "))
# sum = 1
# for i in range(1,a*1):
#     sum = sum*i
# print(sum)
# n = int(input("enetr a fectorial number:- "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact*i
# print(fact)
# a = int(input("enetr a number:- "))
# evensum = 0
# oddsum = 0

# for i in range(1,a+1):
#     if i%2 ==0:
#         evensum =+ i
#         # print("even")
#     else:
#         oddsum =+ i
        
#         # print("odd")
# print(f"even sum is {evensum} and odd sum is {oddsum}")
# a = int(input("enetr a number:- "))
# sum = 1
# for i in range(1,a+1):
#     if a%i ==0:
#         print(f"factors{i}")
#     else:
#         print(f"its not a factors{i}")
# a = int(input("enetr a number:- "))
# sum =0 
# for i in range(1,a):
#     if a%i == 0:
#         sum+=i
# if sum == a:
#     print("your number is perfect")
# else:
#     print("not a perfect")
#         # print(f"{sum} fectorial")
    # print(i)
# a = int(input("enter a number:- "))
# count = 0
# for i in range(1,a+1):
#     if a%i == 0:
#         count += 1
# if count ==2:
#     print("its prime number")
# else:
#     print("its composite number")
# a = int(input("enter a number:- "))
# for i in range(2,(a//2)+1):
#     if a%i == 0:
#         print("your number is not prime")
#         break
# else:
#     print("your number is prime")
# a = int(input("enter a number:- "))
# for i in range(2,(a//2),+1):
#     if a%i ==0:   
#         print("you number is composite")
#         break 
# else:
#     print("your number is not composite")

# a = 10 
# while a>0:
#     print(a)
#     a = a-1

# a = 123
# while a>0:
#     print(a%10)
#     a=a//10
        
# a = int(input("enetr a number:- "))
# sum = 0
# while a != 0:
#     sum = sum + a%10
#     a=a//10
# print(sum)

# a = int(input("enetr a number"))
# rev = 0 
# while a != 0:
#     rev =rev*10+a%10
#     a=a//10
# print(rev)

# a = int(input("enetr a number"))
# copy = a
# rev = 0 
# while a != 0:
#     rev =rev*10+a%10
#     a=a//10
# if rev == copy:
#     print("prlindron")
# else:
#     print("not prlindron")


# tanish bhaiya ki class
# axtra class
# aproch 1 
# a = input("entre a number:- ")
# print(a[: : -1])

# aproch 2
# a = input("enetr a number")
# digit = ""
# for i in str(a)[: : -1]:
#     digit = digit + i 
# print(digit)

# a = input("tell me tha name")
# for i in a:
#     print(a)

# # fibonacci value
# n = int(input("enter a number: "))
# a= 0
# b=1
# for i in range(n):
#     print(a)
#     a,b=b,a+b
    
# largest digit
# a = int(input("enetr a number:- "))
# largest = 0  
# for i in str(a):
#     a = int(i)
#     if a > largest :
#         largest = a
# print(largest)

# guessing game
# import random
# niharika = random.randint(1,50)
# for i in range(5):
#     sneha = int(input("enetr a number: "))
#     if sneha == niharika:
#         print("you won")
#         break
#     if sneha < niharika:
#         print("too small go higher ")
#     if sneha > niharika:
#         print(" too high values go for lower")
# else:
#         print(f"yrr har gaye ap , number hai{niharika}")

# pailndrome
# a =input("enetr a number: ")
# if str(a) == str(a)[::-1]:
#     print(f"number{a} is pailndrome")
# else:
#     print(f"number{a} is not a pailndrome")


# sum = 0 
# while True:
#     n = int(input("enter a number"))
#     if n == 0:
#         break
#     sum += n
# print(sum)

# n = int(input("enetr a number : "))
# rev = 0
# while n!=0 :
#     rev = rev*10+n%10
#     n=n//10
# print(rev)

# armstrong number
# a = int(input("enter a number:- "))
# temp = a
# length = len(str(a))
# sum=0
# while a>0:
#     digits = a%10
#     sum += digits **length
#     a = a//10
# if temp==sum:
#     print("armstrong")
# else:
#     print("not armstrong")


# a = int(input("enter a number: "))
# copy = a
# lenthh = len(str(a))
# sum = 0
# while a>0:
#     digit = a%10
#     sum+= digit**lenthh
#     a = a//10
# if copy==sum:
#     print("armstrong")
# else:
#     print("not armstrong")

# n = 153
# copy = n
# length = len(str(n))
# sum = 0 
# while n>0:
#     sum = sum + (n%10) ** length
#     n = n//10
# if copy == sum:
#     print("rmstrong number")
# else:
#     print("not a armstrong number")

# a = int(input("enter a number: "))
# copy = a
# lenthh = len(str(a))
# sum = 0
# while a>0:
#     digit = a%10
#     sum+= digit**lenthh
#     a = a//10
# if copy==sum:
#     print("armstrong")
# else:
#     print("not armstrong")


# a = int(input("enetr a number:- "))
# largeth = 0
# for i in str(a):
#     a = int(i)
#     if a>largeth:
#         largeth = a
# print(largeth) 

# import random
# a = random.randint(1,40)
# for i in range(5):
#     b = int(input("enetr a number: "))
#     if a==b:
#         print("you won")
#         break
#     if b<a:
#         print("to smole go higher")
#     if b>a:
#         print("too high values go for lowe ")
# else:
#     print(f"ap har gaye ho, number is{a}")

# a = int(input("enetr a number: "))
# if str(a) == str(a)[::-1]:
#     print(f"number{a}is prendron")
# else:
#     print(f"number{a} is not prendron")

# sum = 0
# while True:
#     a = int(input("enetr a number: "))
#     if a ==0:
#         break
#     sum =+ a
# print(sum)

# a = int(input("enter a number: "))
# rev = 0
# while a!=0:
#     rev = rev*10+a%10
#     a = a//10
# print(rev)

# n = int(input("enter a number: "))
# a= 0
# b=1
# for i in range(n):
#     print(a)
#     a,b=b,a+b


# n = int(input("How many times? "))

# for i in range(n):
#     print("hello")

# createing loop on list
# a = [12,34,56,78]
# based on valies
# for i in a:
#     print(i)  # here we access the all value 
# based on index 
# for i in range(0,len(a)):
#     print(a[i])  # this loop can access your index aswell as your values and it give more conrtrol over your list 









































