my_list = []
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))


my_list.append(a)
my_list.append(b)
my_list.append(c)

largest = max(my_list)
smallest = min(my_list)

print("Largest number is: ",largest)

print("Smallest number is:",smallest)