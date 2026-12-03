# '''sum of its digits'''
# n=int(input("enter the number"))
# s=0
# while n>0:
#     digit=n%10
#     s=s+digit
#     n=n//10
# print(s)

'''reverse  a number  in while loop and  without using string conversion'''
# n=int(input("enter the number"))
# rev=0
# while n>0:
#     digit=n%10
#     rev=(rev*10)+digit
#     n=n//10
# print(rev)
# '''palindrome'''
# n=int(input("enter the number"))
# rev=0
# temp=n
# while n>0:
#     digit=n%10
#     rev=(rev*10)+digit
#     n=n//10
#
# if rev==temp:
#     print("palindrome")
# else:
#     print("not palindrome")
#
'''count the number of even and odd digits in a given number'''
n=int(input("enter the number"))
even=0
odd=0
while n>0:
    digit=n%10
    if digit%2==0:
        even+=1
    else:
        odd+=1
    n=n//10
print("EVEN:",even)
print("ODD:",odd)