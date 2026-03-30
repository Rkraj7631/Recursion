'''
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)

print(factorial(int(input("enter a number : "))))
'''
'''
def factorial(n):
    result=1
    if n==0 or n==1:
        return 1
    for i in range(1,n+1):
        result=i*result
    return result

    
print(factorial(int(input("Enter a Number : "))
'''
'''
def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)

a=int(input("Enter a Number : "))
for i in range(a):
    print(fibonacci(i), end="")
'''
'''
def sum_digit(n):
    if n==0:
        return 0
    return n%10+sum_digit(n//10)

print(sum_digit(245654))
'''
'''
def power(a,b):
    if b==0:
        return 1
    return a*power(a,b-1)

print(power(2,5))
'''
'''
#Check palindrome using recursion

def palindrome(n, rev=0, temp=None):
    if temp is None:
        temp=n

    if n==0:
        return rev == temp

    rev=rev*10+n%10
    return palindrome(n//10,rev,temp)
print(palindrome(121))
print(palindrome(1234))
'''

'''
#GCD using recursion

def gcd(a, b):
    if b==0:
        return a
    return gcd(b,a%b)
print(gcd(2,235))
'''

'''
#Binary search using function


def binary_search(arr, target):
    low=0
    high=len(arr)-1
    while low <= high:
        mid=(low+high) //2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low=mid+1
        else:
            high=mid-1

    return-1

arr=[2,4,6,8,10,12,14,16]
target=4
result=binary_search(arr,target)

if result !=-1:
    print("Element found at index :", result)
else:
    print("Element not found")
'''

'''
# Write lambda for even numbers

def even(n):
    return (lambda x:n%2==0)(n)

print(even(102))
'''

'''
# Map function to square list

def square_list(lst):
    return list(map (lambda x: x*x,lst))
print(square_list([2,3,4,5,2,4,6]))
'''

'''
# Filter function for primes

def is_prime(n):
    if n<=1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True

def prime(lst):
    return list(filter(lambda x: is_prime(x),lst))
print(prime([2,65,1,3,4,1,1564,7,53]))
'''    






    
    
