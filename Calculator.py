print("Hello User")
print("I'm your vertual calculator.")

def sum(a,b):
    return a+b

def sub(a,b):
    return a-b

def div(a,b):
    return a/b

def mul(a,b):
    return a*b

a = int(input("Enter number 1 : "))
b = int(input("Enter number 2 : "))

print(sum(a,b))
print(sub(a,b))
print(div(a,b))
print(mul(a,b))