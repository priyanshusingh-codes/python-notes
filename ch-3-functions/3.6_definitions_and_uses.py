#Python must execute a function definition before the function is called. A reliable structure is to define functions first and call them afterward.
def show_message():
    # Function body runs only when called
    print("Functions help organize programs.")

show_message()  # The definition exists before this call
#Calling a function before Python has executed its definition causes a NameError: