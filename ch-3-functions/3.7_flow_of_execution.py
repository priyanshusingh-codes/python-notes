#Flow of Execution
#Flow of execution is the order in which Python runs statements.

#Normally, Python starts at the first statement and proceeds downward. When it reaches a function call, it:
#1. Jumps to that function’s body.
#2. Executes the body.
#3. Returns to the statement after the call.



def first():
    # This runs second
    print("Inside first()")

def second():
    # This runs fourth
    first()
    print("Back inside second()")

print("Start")  # Runs first
second()        # Runs third; calls first()
print("End")    # Runs last