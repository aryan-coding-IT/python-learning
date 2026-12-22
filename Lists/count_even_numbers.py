my_list = []
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))


my_list.append(a)
my_list.append(b)
my_list.append(c)

print("List:",my_list)

count = 0
for num in my_list:
    if(num % 2 == 0):
        count+= 1

print("Even numbers count is:",count)
