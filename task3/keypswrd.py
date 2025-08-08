"""

This program is used to generate a strong random password
Stored letters ,numbers and special characters each on a seperate list of strings to join them easily
Used choice function from random module to return random letters,numbers or special characters from those lists
Stored all returned values on a list
Whether to return letter,number or special character depends on randint function from random module
It returns an integer which value determine which block is accessed 
List storing all returned values will get joined to a string to get the Generated Password

"""
import random


def randompassword(num):
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
               'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

    # Saved numbers as strings to join them into one string
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

    special_chars = [
        '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
        '-', '_', '=', '+', '[', ']', '{', '}', '\\', '|',
        ';', ':', ',', '<', '.', '>', '/', '?',
        '`', '~', ' '
    ]
    # Empty List to store all random values return by choice() function from random module
    list = []

    for i in range(num):
        tmp = random.randint(0, 3)
        if tmp == 0:
            list.append(random.choice(special_chars))
        elif tmp == 1:
            list.append(random.choice(numbers))
        else:
            if tmp == 3:
                # used lower method to return lowercase letters
                list.append((random.choice(letters)).lower())
            else:
                list.append(random.choice(letters))
    return "".join(list)  # used string method join() to return a string


# Used an infinite loop that terminates when user enters suitable input to ensure that program run as wished
while (True):
    userinput = int(input("Enter length of password required : "))
    if userinput > 0:
        break

password = randompassword(userinput)
print(f"Password :{password}")
