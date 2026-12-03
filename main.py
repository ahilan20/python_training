'''write a python program get user name as input and print with a welcome message'''

# Username=input("enter your name: ")
# print("Welcome", Username)

'''write a python program to get two numbers as input and display their sum '''
# a=int(input("enter the first number"))
# b=int(input("enter the second number"))
# print(f"the sum of the {a}+{b}=",a+b)

'''write a python program to get student name,age, and college name and display the details of the student'''

# nm=input("enter your student name :")
# age=int(input("enter your age :"))
# college=input("enter your college name :")
#print("***student details***")
# print("name:",nm)
# print("age:",age)
# print("college:",college)

'''write a python program to get two nums and display their sum , addition,subtraction,multiplication,division'''
# a=int(input("enter the first number:"))
# b=int(input("enter the second number:"))
# print(f"the sum of the {a}+{b}=",a+b)
# print(f"the sub of the {a}-{b}=",a-b)
# print(f"the multip of the {a}*{b}=",a*b)
# print(f"the sdivi of the {a}/{b}=",a/b)

'''write a python program to get a rectangle's length and width and display its area'''
#
# l=int(input("enter the length of the rectangle:"))
# w=int(input("enter the width of the rectangle:"))
# print(f"the length of the rectangle is {l} and width is {w}, the area is :",l*w)

'''write a python program to get a input number and print its  square and  cube'''
# n=int(input("enter the number"))
# print(f"square of {n}:",n**2)
# print(f"cube of {n}:",n**3)
#
'''write a python program to get students 5 sub marks and display the  total'''
# lst=[]
# for i in range(5):
#     subject=int(input(f"Enter your subject {i+1} mark :"))
#     lst.append(subject)
#
# print("total marks:",sum(lst))
# print("average:",sum(lst)/len(lst))

'''write a python program to get radius of circle and display its area'''
# r=int(input("enter the radius of circle:"))
# print(f"the area of circle with radius {r}:",3.14*r**2)

'''write a python program to get an employee's name , id , and salary and display the employee details'''
# nm=input("enter your employee name :")
# id=int(input("enter employee id :"))
# salary=int(input("enter employee salary :"))
# print("***Employee Details***")
# print("Name:",nm)
# print("ID:",id)
# print("Salary:",salary)

'''write a python program to get  temp in celcius and display as fahrenheit'''
# c=int(input("enter temperature in celcius"))
# print(f"the temperature {c} in fahrenheit is :",(c*1.8)+32)f

# password = input("Enter a password: ")
#
# # Check the 3 conditions
# has_length = len(password) >= 8
# has_digit = any(char.isdigit() for char in password)#any(condition then the loop )the loop picks each.......
# # ......elmt and that elmt goesthrough the condition
# has_special = any(not char.isalnum() for char in password)
#
# if has_length and has_digit and has_special:
#     print("Valid password!")
# else:
#     print("Invalid password. Must be at least 8 characters with 1 digit and 1 special character.")

 #OR
# char_list = list(input("Enter a password: "))
# digits = []
# specials = []
#
# for c in char_list:
#     if c.isdigit():
#         digits.append(c)
#     elif not c.isalnum():
#         specials.append(c)
#
# if len(char_list) >= 8 and len(digits) > 0 and len(specials) > 0:
#     print("Valid password!")
# else:
#     print("Invalid password.")
# a=int(input("enter a:"))
# b=int(input("enter b:"))
#
# print("Binary A:",bin(a)[2:])
# print("Binary B:",bin(b)[2:])
#
# print("AND",a & b)
# print("or",a|b)
# print("XOR", a^b)

# a=input("ent:")
# b=int(a)
# digit_sum=0
#
# for i in a:
#     digit_sum=digit_sum+int(i)
#
# if b%digit_sum==0:
#     print("harshad")
# else:
#     print("not")

# a=int(input("enter num1"))
# b=int(input("enter num2"))
#
# x,y=a,b
#
# while y!=0:
#     x,y=y,x%y
# gdc=x
#
# lcm=(a*b)/gdc
#
# print(lcm)
# print(gdc)


# num = int(input("Enter a number: "))
#
# if num <= 1:
#     print("Not a prime number")
# else:
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             print("Not a prime number")
#             break
#          else:
#             print("Prime number")
from datetime import datetime
date =input("enter date in format YYYY-MM-DD:")
try:
    datetime.strptime(date,"%Y-%m-%d")
    print("valid")
except ValueError:
    print("not valid")