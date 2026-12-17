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

n=int(input("enter numder:"))
fact=1
for i in range(1,n+1):
    fact=fact*i

print(fact)