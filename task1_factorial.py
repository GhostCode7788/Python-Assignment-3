def norm_factorial(num):
    fact=1
    for i in range (1,num+1):
        fact=fact*i
    return fact
num=int(input("Enter the no. (Normal Function):"))
print(f"The factorial of {num} is {norm_factorial(num)}")

def recur_factorial(num):
    if num == 1 or num == 0:
        return 1
    else:
        fact=num*recur_factorial(num-1)
    return fact
num2=int(input("Enter the no. (Recursive Function)"))
print(f"The factorial of {num2} is {recur_factorial(num2)}")
         