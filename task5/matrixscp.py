"""
Matrix script problem
Used numpy to store 2D array and apply matrix functions 
Imported regex module to convert remove sequence of special words to space .

"""

import numpy as np
import re

rows = int(input("No.of rows : "))
columns = int(input("No.of Columns : "))

symbols = np.array(['!', '@', '#', '$', '%', '&', ' '])
# Used a for loop to get list from user and append it to a list of lists
listoflists = []
for _ in range(rows):
    lists = [input(f"value {i+1} : ") for i in range(columns)]
    listoflists.append(lists)
# Converting list to 2Darray
matrix = np.array(listoflists)
print(matrix)
# Transpose of matrix
transpose_mat = matrix.transpose()

string = ''.join(map(str, transpose_mat.flatten()))
print(string)

output = re.sub(r'(?<=[A-Za-z0-9])[^A-Za-z0-9]+(?=[A-Za-z0-9])', ' ', string)
print(output)
