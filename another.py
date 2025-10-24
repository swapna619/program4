num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1*num2
if num2 != 0:
    division = num1 / num2
else:
    division = "Undefined (cannot divide by zero)"
print("\nResults:")
print(f"The sum of {num1} and {num2} is: {addition}")
print(f"The difference between {num1} and {num2} is: {subtraction}")
print("Multiplication =", multiplication)
print("Division =",division)