"""
Maximize it Problem
Used several infinite loops to get suitable input from user 
This program is just Implementation for eqn S = (f(X1) + f(X2) + . . . + f(Xk)) %M
where f(X) = X^2
"""

# infinite Loop to get suitable no. of lists
while True:
    no_of_list = int(input("Enter no of lists K : "))
    if no_of_list >= 1 and no_of_list <= 7:
        break
    else:
        print("Between 1 and 7 ")

# Infinite loop to get suitable Max
while True:
    maxmod = int(input("Enter M : "))
    if maxmod >= 1 and maxmod <= 1000:
        break

# This variable is used to store sum of maxnumbers after squaring each one
sumofmax = 0

for i in range(no_of_list):
    numbers = []
    while True:
        no_of_elements = int(input("Enter no. of elememts :  "))
        if no_of_elements >= 1 and no_of_elements <= 7:
            break
    for i in range(no_of_elements):
        numbers.append(int(input("Enter element : ")))
    sumofmax += max(numbers)**2

# performing eqn and printing result
result = sumofmax % maxmod
print(result)
