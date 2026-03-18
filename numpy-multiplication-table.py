import numpy as np

'''Project 2 — Multiplication Table Generator
Task: Create a 12×12 multiplication table.
    : Use broadcasting.'''

array1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]])
array2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12]])

multi_table = array1 * array2

print(multi_table)  #creating a table using broadcasting
print("\n")
print(np.sum(multi_table, axis=0))  #sum of each column
print(np.sum(multi_table, axis=1))  #sum of each row

'''cleaner version
array1 = np.arange(1,13)
array2 = np.arange(1,13).reshape(12,1)
'''