# Find greatest between 3 numbers 

a=int(input("Enter 1st Number :"))
b=int(input("Enter 2nd Number :"))
c=int(input("Enter 3rd Number :"))

if a>b and a>c:
    print("a is big")
elif b>c:
    print("b is big")
else:
    print("c is big")
    