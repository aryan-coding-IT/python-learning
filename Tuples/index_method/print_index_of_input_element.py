my_tuple = []

num1 = input("Enter first number:")
num2 = input("Enter second number:")
num3 = input("Enter third number:")
num4 = input("Enter fourth number:")
num5 = input("Enter fifth number:")



my_tuple.append(num1)
my_tuple.append(num2)
my_tuple.append(num3)
my_tuple.append(num4)
my_tuple.append(num5)

indexing_number = input("Enter a number:")

if(indexing_number in my_tuple):
    print(my_tuple.index(indexing_number))
elif(indexing_number != my_tuple):
    print("Not found !")

print(my_tuple)