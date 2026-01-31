#write a python progarm that prints multiplication table of a number usyng for loop
number =int(input("Enter a number to print its multiplacation table:"))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
    