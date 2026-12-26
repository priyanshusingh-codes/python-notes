#Composition means combining smaller expressions or function calls to create a larger expression. A function argument can be a value, variable, arithmetic expression, or another function call.
import math

degrees = 45

# The argument is an arithmetic expression
sine_value = math.sin(degrees * math.pi / 180)
print(sine_value)  # Approximately 0.7071