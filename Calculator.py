X = int(input("Enter value: "))
Y = int(input("enter second value:"))
operator = input("Enter operator to use (+,-,*,/): ")
if operator in ('+,-,*,/'):
    print(f"operator used:{operator}")
    if operator in('+'):
        print(f"{X}+{Y}={X +Y}")
    elif operator in('-'):
        print(f"{X}-{Y}={X - Y}")
    elif operator in ('*'):
        print(f"{X}*{Y}={X * Y}")
    elif operator in ('/'):
        print(f"{X}/{Y}={X / Y}")    
else:
    print("Gay aaah bih that aint an op? f u ")
input("press enter to exit...")