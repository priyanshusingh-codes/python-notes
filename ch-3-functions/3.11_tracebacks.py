#A traceback is the sequence of function calls Python displays when an exception occurs. It helps identify where the error happened and which calls led there.
def divide_by_zero():
    # This line raises ZeroDivisionError
    return 10 / 0

def calculate():
    # Calls the function that fails
    return divide_by_zero()

calculate()