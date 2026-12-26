#Arguments can be values, variables, or expressions:
import math
def print_twice(value):  # value is a parameter
    print(value)
    print(value)
message = "Hello"

print_twice(message)                 # Pass a variable
print_twice("Go! " * 3)              # Pass an expression
print_twice(math.cos(math.pi))       # Pass a function result


#Python evaluates an argument expression before passing its value to the function.