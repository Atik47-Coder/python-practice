def isPalindrome(a):
    b=""
    for i in range(len(a)-1,-1,-1):
        b+=a[i]
    return a==b

a=input("Enter anything : ")
if isPalindrome(a):
    print("Palindrome")
else:
    print('Not palindrome')