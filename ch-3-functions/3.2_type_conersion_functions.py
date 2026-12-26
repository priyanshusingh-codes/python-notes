#int() converts a value to an integer when possible.

print(int("32"))    # 32
print(int(3.999))   # 3
print(int(-2.3))    # -2

#float() converts a number or numeric string to a floating-point number.

print(float(32))         # 32.0
print(float("3.14159"))  # 3.14159

#str() converts a value to its string representation.

age = 20
message = "Age: " + str(age)  # Convert age so it can join the string
print(message)                # Age: 20