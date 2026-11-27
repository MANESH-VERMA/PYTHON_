n1,n2,n3=int(input("Enter first number=")),int(input("Enter second number=")),int(input("Enter third number="))
if n1>n2 and n1>n3:
    print(f"{n1} is the larger")
elif n2>n1 and n2>n3:
    print(f"{n2} is the larger")
else:
    print(f"{n3} is the larger")