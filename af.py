'''write a python program to check whether a  num is positive and even using logical AND OPTR'''
# y="go"
# while y!="y":
#  n=int(input("Enter a number: "))
#
#  if(n%2==0 and n>0):
#     print("The number is positive and even")
#  elif(n%2==0 and n<0):
#     print("The number is negative and even")
#  elif(n%2!=0 and n>0):
#     print("The number is positive and odd")
#  elif(n%2!=0 and n<0):
#     print("The number is negative and odd")
#  else:
#     print("invalid input")
#
#  y=input("wanna continue (go / stop): ").lower()
#  if y=="stop":
#       break
#  else:
#       continue

'''write a python program to check whether a person is eligible to vote '''
#
# age=int(input("Enter your age: "))
# if age>=18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

'''write a python prog to check whether a num is didvisble by both 3 and 5'''

# n=int(input("Enter a number: "))
# if(n%3==0 and n%5==0):
#     print("The number is divisible by 3 and 5")
# elif(n%3==0 ):
#     print("The number is divisible by 3")
#
# elif(n%5==0 ):
#   print("The number is divisible by 5")
#
# else:
#     print("The number is not divisible by  both 3 and 5")


'''write a py prog to check whether a num is between 10 and 50'''

# num=int(input("Enter a number: "))
# if num>=10 and num<=50:
#     print("The number is between 10 and 50")
# else:
#     print("The number is not between 10 and 50")


'''write  a py prog to check whether a student passed both math and science exam (marks greates or eql to 35)'''

# m1=int(input("Enter a mathematics mark of the student : "))
# m2=int(input("Enter a science exam mark of the student : "))
#
# if(m1>=35 and m2>=35):
#     print("The student got passed both math and science exam")
# elif(m1>=35):
#     print("The student got passed only in math exam")
# elif(m2>=35):
#     print("The student got passed only in science exam")
# else:
#     print("The student got failed in both exam")


'''write a python program to check wheter a num is divisible by either 2 or 7'''
# num=int(input("Enter a number: "))
# if num%2==0 or num%7==0:
#     print("The number is divisible by either 2 or 7")
# else:
#     print("The number is not divisible by either 2 or 7")

'''write a py prog to check whether a person is eleigible for driving license age >=18 and test passed '''

# age=int(input("Enter a age: "))
# if age<18:
#     print("you are under 18 not eligible")
# else:
#  passed=input("passed the driving test or not (yes/no): ").lower()
#  if age>=18 and passed=="yes":
#     print("you are eligible for driving license")
#  elif age>=18 and passed=="no":
#     print("you failed in driving test, try again")
#  else:
#     print("invalid inputs")

'''write a py program is given character is vowel or not '''
# a=input("Enter a character: ").lower()
# if a in "aeiou":
#     print("it is a vowel")
# else:
#     print("not vowel")
#
# if a > b:
#     if a > c:
#         print(a, "is greater")
#     else:
#         print(c, "is greater")
# else:
#     if b > c:
#         print(b, "is greater")
#     else:
#         print(c, "is greater")
#
# year = int(input("Enter a year: "))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")

from datetime  import datetime

date_input = input("Enter date (DD-MM-YYYY): ")

try:
    datetime.strptime(date_input, "%d-%m-%Y")
    print("Valid date")
except ValueError:
    print("Invalid date")