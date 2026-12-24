import numpy as np

x = [1, 2, 3, 4]
y = np.array([1, 2, 3, 4])

print(np.sqrt(y))

print(y[2])
print(sum(y))

z = np.random.randint(1, 10, 5) 
print(z)

print(np.sort(z))
z1 = np.delete(z, 2)
print(z1)

foo = np.arange(1, 10, 1) # Sets range of values from 1 to 9
print(foo)
goo = np.delete(foo, np.random.randint(0, len(foo))) # Delete one random value
print(np.sum(foo)-np.sum(goo)) # Finds number missing from range of values

mat1 = np.array([[1,2,3], [4,5,6], [7,8,9]]) # 3x3 matrix
print(mat1)
print(np.sum(mat1)) # Total sum of matrix
print(np.sum(mat1[0, :])) # First row, all columns
print(np.sum(mat1[:, 0])) # First column, all rows
print(np.diag(mat1)) # Diagonal of matrix
print(np.triu(mat1)) # Upper triangular
print(np.tril(mat1)) # Lower triangular

mat2 = np.array([[3,1,2], [7, 2, 1], [2, 3, 1]])
print(mat2)
mat3 = np.matmul(mat1, mat2) # Matrix multiplication
print(mat3) 
print(np.concatenate((mat1, mat2))) # Joins a sequence of arrays on top
print(np.concatenate((mat1, mat2), axis=1)) # Concatenates side by side
print(np.size(foo)) # Prints size of matrix
mat4 = np.reshape(foo, (3, 3))  # 3x3 = 9 elements
# or
mat4 = np.reshape(foo, (1, 9))  # 1x9 = 9 elements
print(mat4)
foo = np.arange(100)            # Creates an array of 100 elements (0 to 99)
mat4 = np.reshape(foo, (10, 10))
print(mat4[3, 4])               # Outputs 34


# Create a 10x10 random integer matrix
hoo = np.reshape(np.random.randint(1, 100, 100), (10, 10))
print(hoo)

print(np.sum(hoo[2, :])-np.sum(hoo[6, :])) # Add 3rd row + 7th row

yoo = np.sort(hoo) # Sort matrix from least to greatest
print(yoo[:, 0]) # Sum least elements


