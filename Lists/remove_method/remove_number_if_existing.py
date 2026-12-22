my_list = []

num1 = input("Enter first number:")
num2 = input("Enter second number:")
num3 = input("Enter third number:")

my_list.append(num1)
my_list.append(num2)
my_list.append(num3)

print("Original list: ",my_list)

remove_number = input("Enter romove number:")

if(remove_number in my_list):
    my_list.remove(remove_number)
elif(remove_number != my_list):
    print("Not found !")

print(my_list)