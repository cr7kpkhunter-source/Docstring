def factorial(n):
    """This Recursive Function to check the Factorial of a number"""
    if n==0 or n==1 :
        return 1
    else:
        return n*factorial(n-1)
print(factorial.__doc__)
print("Factorial of 10 is:",factorial(10))