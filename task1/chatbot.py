"""
Simple chatbot that performs simple arithmatic 
It can also fill your time by asking random question 
Use dict to store answers 
Used list to store answers to a single question

"""
# addition


def add(num):
    tmp = 0
    for i in range(num):
        num = int(input(f"Value {i+1} :"))
        tmp += num
    return tmp

# subtraction


def sub(num):
    tmp = 0
    for i in range(num):
        num = int(input(f"Value {i+1} :"))
        if i == 0:
            tmp = num
            continue
        tmp -= num
    return tmp

# Multiplication


def mult(num):
    tmp = 1
    for i in range(num):
        tmp *= float(input(f"Value {i+1} : "))
    return tmp

# Function generating questions


def questions(data):
    counter = 0
    while True:
        inp = input("C : To continue or Q : to quit \n").strip()
        if inp.lower() in ['quit', 'q']:
            break
        else:
            if counter == 0:
                data['rudest animal'] = input(
                    "If animals could talk, which species would be the rudest? ")
                counter += 1
            elif counter == 1:
                data['skil'] = input(
                    "If you could instantly master one skill (without practicing), what would it be? ")
                counter += 1
            elif counter == 2:
                data['talent'] = input(
                    "What’s the most useless talent you have? ")
                counter += 1
            elif counter == 3:
                data['fight'] = input(
                    "Would you rather fight one horse-sized duck or 100 duck-sized horses? ")
                counter += 1
            elif counter == 4:
                data['back in time'] = input(
                    "If you could time travel but only to observe (not change anything), where/when would you go? ")
                counter += 1
            elif counter == 5:
                list = []
                ans = input("Is a hot dog a sandwich?[Y,No]Debate me.").strip()
                if ans.lower() in ['yes', 'y']:
                    why = input("why ? ")
                    list.append(why)
                else:
                    why = input("why ? ")
                    list.append(why)

                data['Hotdoq question'] = list
                counter += 1
            else:
                print(
                    f"Sorry {data['name']} , You finished all  saved questions ")


# dict used to store user input and answers
data = {}

data['name'] = input("Hello, What's your name ? ")

# Infinite loop to generate chatbot
while True:
    user_inp = input(
        f"What do you want to do {data['name']} ? (Addition,Subtraction,Multiplication,division) or  Chat \n to quit enter q \n").strip()
# Used string methods (lower() and strip()) to make sure user input does not cause any errors
    if user_inp.lower() in ["add", "addition", "+"]:
        no_of_values = int(input("NO. of values  : "))
        print(add(no_of_values))

    elif user_inp.lower() in ["subtraction", "sub", "-"]:
        no_of_values = int(input("NO. of values  : "))
        print(sub(no_of_values))

    elif user_inp.lower() in ["multiplication", "mult", "*"]:
        no_of_values = int(input("NO. of values  : "))
        print(mult(no_of_values))

    elif user_inp.lower() in ["division", "div", "/"]:
        num1 = float(input("Num1 : "))
        num2 = float(input("Num2 : "))
        print(num1/num2)

    elif user_inp.lower() in ["nothing", "quit", "q", "no"]:
        break

    elif user_inp.lower() in ["chat", "c"]:
        print("Let's chat")
        data['age'] = input("How old are you ? ")
        questions(data)
        break

    else:
        print(" Sorry Programmed to do specific tasks")

print(f"Bye {data['name']}")
