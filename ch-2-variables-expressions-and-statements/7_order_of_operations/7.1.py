#Python uses precedence rules to decide which operation to perform first. A useful guide is PEMDAS:
#1. Parentheses
#2. Exponentiation
#3. Multiplication and division
#4. Addition and subtraction
#Operations at the same level generally run from left to right. Use parentheses to make your intention clear.

print(2 + 3 * 4)       # 14: multiply before adding
print((2 + 3) * 4)     # 20: parentheses first
print(2 ** 1 + 1)      # 3: exponentiation before addition
print(6 + 4 / 2)       # 8.0: division before addition