a =int(input("Enter first number:"))
b =int(input("Enter second number:"))
c =int(input("Enter third number:"))


if(a > b and a < c ) or (a > c and a < b):
    secondlargest = a

elif(b > a and b < c) or (b > c and b < a):
    secondlargest = b
    
else:
    secondlargest = c

print("Second largest number is:",secondlargest)