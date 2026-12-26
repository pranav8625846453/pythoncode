# 1. Print numbers from 1 to N.
# 2. Find the sum of first N natural numbers.
# 3. Find the factorial of a number.
# 4. Check whether a number is even or odd.
# 5. Check whether a number is prime.
# 6. Reverse a number.
# 7. Check whether a number is palindrome.
# 8. Find the sum of digits.
# 9. Generate the Fibonacci series.
# 10. Find GCD and LCM of two numbers.
# 11. Check whether a number is Armstrong.
# 12. Find the largest among three numbers.
# 13. Swap two numbers without a third variable.
# 14. Count the number of digits.
# 15. Print multiplication tables.

'''n=int(input("enter number:"))

sum=0
for i in range(1,n+1):
    sum+=i

print(sum)
'''

# n=int(input("enter numder:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i

# print(fact)

# n=int(input("enter"))

# if n % 2==0:
#     print("even")
# elif n%2==1:
#     print('odd')
# else :
#     print("0")
'''
from numpy import rint


n=int(input("enter"))

for i in range(2,n+1):
    if n<=1:
        print("not prime")
        
    else:
        for i in range(2,n+1):
            if n%i==0:
                print("not")
                break

            else:
                print("prime")  
'''

# n=input("enter")
# for i in range(len(n),0,-1):
#     print(i,end="")


# n=input("enter")

# for i in range(0,len(n)+1):
#     for j in range(len(n)-1,i,-1):
#         if n[i]==n[j]:
#             print("palindrome")
#             break
#         else:
#             print("not palindrome")
            


# n=int(input("enter"))
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit
#     n=n//10

# print(sum)

# n=int(input("enter"))
# a=0
# b=1
# for i in range(0,n):
#     print(a,end=" ")
#     fib=a+b
#     a=b
#     b=fib
    

n=12
m=18
i=1
j=1
while n+1>i or m+1>j:
    if n%i==0 and m%j==0:
        print(i)
        print("A",j)
    i+=1
    j+=1