marks = {}

p = int(input("Enter physics:"))
marks.update({"physics" : p})

c = int(input("Enter chemistry:"))
marks.update({"chemistry" : c})

m = int(input("Enter math:"))
marks.update({"math" : m})

print(marks)