

def factorial(num):
    fact=1
    if num==1:
        return 1
    else:
        fact=num*factorial(num-1)
        return fact

num = int(input("Enter a number: "))
print(f"Factorial of {num} is : {factorial(num)}")