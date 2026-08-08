import math
def isPrime(number):
    if(number<2):
        return False
    for i in range(2,math.isqrt(number)+1,1):
        if(number%i==0):
            return False
    return True

n=int(input("Enter a number : "))
if isPrime(n):
    print("The number is a prime number",end=" ")
else:
    print("The number isn't a prime number",end=" ")