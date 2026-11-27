print("Assign multiple values to multiple variables")
num1, num2, num3 = 10, 20, 30
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variable references are:", id(num1), id(num2), id(num3))

print("Assign single value to multiple variables")
num1=num2=num3=10
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variable references are:", id(num1), id(num2), id(num3))

print("If value more than 255")

print("Assign single value to multiple variables")
num1, num2, num3 = 257,257,257
print("number1 values", num1)
print("number2 values", num2)
print("number3 values", num3)
print("All variable references are:", id(num1), id(num2), id(num3))

print("Swapping two numbers")
a, b = 10, 20
print("Before swapping")
print(a, b, id(a), id(b))
a, b = b, a
print("After swapping")
print(a, b, id(a), id(b))

