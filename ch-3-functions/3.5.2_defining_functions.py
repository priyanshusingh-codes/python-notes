#A function can call another function
def print_lyrics():
    # Display two lines
    print("I sleep all night.")
    print("I work all day.")

def repeat_lyrics():
    # Call print_lyrics() twice
    print_lyrics()
    print_lyrics()

repeat_lyrics()  # Start the calls