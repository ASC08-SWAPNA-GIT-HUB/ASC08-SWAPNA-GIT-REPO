def simple_calculator(a,b):
    print(f"{a}+{b}={a+b}")
    print(f"{a}-{b}={a-b}")
    print(f"{a}*{b}={a*b}")
    
    if b!= 0:
        print(f"{a}/{b}={a/b}")
    else:
        print("not")
try:
    a=float(input("enter the first number:"))
    b=float(input("enter the first number:"))
except Exception:
    print("invalid")
    exit
simple_calculator(a,b)