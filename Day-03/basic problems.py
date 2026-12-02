n = int(input())
total_cost = n*5
# Multiply the values
print("Total cost =", total_cost)


print("---------------")

notebooks = int(input("Number of notebooks: "))
price = notebooks * 40  # Multiply the values.
print("Total price =", price)

print("---------------")

money = int(input("Available money: "))
bag_price = int(input("Bag price: "))
remaining = money - bag_price  # Subtract the values.
print("Remaining money =", remaining)

print("----------------")

mark1 = int(input("Subject 1 marks: "))
mark2 = int(input("Subject 2 marks: "))
mark3 = int(input("Subject 3 marks: "))
total = mark1 + mark2 + mark3  # Add the values.
print("Total marks =", total)

print("--------------")

mark1 = int(input("Subject 1 marks: "))
mark2 = int(input("Subject 2 marks: "))
mark3 = int(input("Subject 3 marks: "))
average = (mark1 + mark2 + mark3) / 3  # Add the values.
print("Average =", average)

print("--------------")

chocolates = int(input("Number of chocolates: "))
students = int(input("Number of students: "))
each_student_gets = chocolates // students  # Find the whole quotient.
print("Each student gets =", each_student_gets)

print("----------")

chocolates = int(input("Number of chocolates: "))
students = int(input("Number of students: "))
remaining = chocolates % students  # Find the remainder.
print("Remaining chocolates =", remaining)

print("--------------")

hours = int(input("Hours: "))
minutes = hours * 60  # Multiply the values.
print("Minutes =", minutes)

print("------------")

original_price = int(input("Original price: "))
discount = int(input("Discount amount: "))
final_price = original_price - discount  # Subtract the values.
print("Final price =", final_price)

print("---------------")

salary = int(input("Monthly salary: "))
bonus = int(input("Bonus: "))
total_salary = salary + bonus  # Add the values.
print("Total salary =", total_salary)

print("---------------")

eggs = int(input("Number of eggs: "))
cost = eggs * 7  # Multiply the values.
print("Total cost =", cost)

print("---------------")

days = int(input("Number of days: "))
hours = days * 24  # Multiply the values.
print("Hours =", hours)

print("--------------")

litres = int(input("Litres of petrol: "))
cost = litres * 105  # Multiply the values.
print("Total cost =", cost)

print("-------------")

a = int(input("First number: "))
b = int(input("Second number: "))
a = a + b  
b = a - b
a = a - b
print("After swapping:")
print("a =", a) 
print("b =", b)

print("---------------")

rice_quantity = int(input("Rice quantity: "))
rice_price = int(input("Rice price: "))
oil_quantity = int(input("Oil quantity: "))
oil_price = int(input("Oil price: "))
rice_cost = rice_quantity * rice_price  # Multiply the values.
oil_cost = oil_quantity * oil_price  # Multiply the values.
total_bill = rice_cost + oil_cost  # Add the values.
print("Total bill =", total_bill)

print("---------------")

number = int(input("Number: "))
exponent = int(input("Exponent: "))
result = number ** exponent  # Calculate the power.
print("Result =", result)

print("---------------")

number = int(input("Number: "))
divisor = int(input("Divisor: "))
quotient = number // divisor  # Find the whole quotient.
remainder = number % divisor  # Find the remainder.
print("Quotient =", quotient)  # Display the answer.
print("Remainder =", remainder)
