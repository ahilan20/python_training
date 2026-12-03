# '''range() function is used to return a range of numbers'''
# for i in range(1,101):
#     print(i)
# '1'
# for i in range(1,11):
#     print(i)
# '2'
# for i in range(10,0,-1):
#     print(i)
# "3"
#
# for i in range(2,21,2):
#     print(i)
# "4"
# for i in range(1,21,2):
#     print(i)
#
# "5"
# for i in range(1,101):
#     print(i)
# '''odd or even using if statement'''
#
# for i in range(1,21):
#     if i%2==0:
#         print(i)
# for i in range(1,21):
#     if i%2!=0:
#         print(i)
#
#
# lst=[12,23,45,67,78,90]
# n=len(lst)
# y=0
# key=78
# for i in range(n):
#     if lst[i]==key:
#         y=lst[i]
#         break
# print(y,"found")

# n=int(input("enter= no. of students:"))
# s=0
# for i in range(1,n+1):
#    s=s+i
# print(s)
#
# for i in range(1,11):
#     print(f"{5}x{i}={5*i}")

# n=int(input("enter num:"))
# i=0
# sum=0
# while i<=n:
#     sum=sum+i
#     i=i+1
#
# print(sum)

# for i in range(1,5):
#     for z in range(1,7):
#         print("*",end=" ")
#     print()

# row=5
# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

# lst=[10,20,30,40,10,20,50]
# dup=[]
# for i in lst:
#     if lst[i]==lst[i]:
#         dup.append(i)
# print(dup)

lst = [5, 2, 3, 6, 6, 5]

unique = list(set(lst))
unique.sort(reverse=True)

print("Second highest score:", unique[1])