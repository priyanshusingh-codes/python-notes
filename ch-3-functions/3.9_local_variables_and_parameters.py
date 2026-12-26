#A variable created inside a function is local to that function. It can be used there, but it cannot normally be accessed from outside.
def combine_and_print(first, second):
    combined = first + second  # combined is local to this function
    print(combined)

combine_and_print("Good ", "morning!")

# print(combined)  # NameError: combined is not available here