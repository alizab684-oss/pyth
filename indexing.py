import numpy as np


# A=np.array([1, 2, 3, 4, 5,])
# print(np.sum(A))
# print(np.sum(A , axis=0))

# The code snippet is importing the NumPy library and creating two NumPy arrays `arr` and `b`.
# import numpy as np

# arr = np.array([[1, 2] , [3, 4]])
# b = np.array([[5, 6] , [7, 8]])
# print(arr[-1])    
# print(arr[1])    
# print(np.sum(arr))
# print(np.sum(arr , axis=0) )  #column wise
# print(np.sum(arr , axis=1) )  #row wise
# # print(np.sum(arr , axis=1) )  #row wise
# print(np. argmax(arr))
# print(arr)
# print(np. cumsum(arr))
# print(np. cumprod(arr))
# print(np. std(arr))
# print(np.sin(arr))
# print(np. exp(arr))
# print(np. log(arr))
# print(np. sqrt(arr))
# c =np.array([9, 10])
# d =np.array([11, 12])
# print(arr,b)
# print(arr@b,np.dot(c,d))
# # print(np.where(arr==2, true,false))
# print(np.where(arr > 10, 'true', 'false'))
# arr=np.random.rand(5,5)
# print(np.fill_diagonal(arr,0))
# print(arr)

# # number 1
# import numpy as np

# a = np.arange(20).reshape(4, 5)
# print("Array a:\n", a)
# row_sums = np.sum(a, axis=1)
# print("\nRow sums:", row_sums)





# # number 2
# x = np.linspace(0, 2*np.pi, 100)
# y = np.sin(x)

# indices = np.where(y > 0.9)

# print("Indices:", indices)
# print("x values:", x[indices])
# print("sin(x) values:", y[indices])



# # number 3

# M = np.arange(100).reshape(10, 10)

# # Use np.tril_indices to get indices below main diagonal
# M[np.tril_indices(10, -1)] = -1

# print(M)


# # number 4

# A = np.random.randint(1, 10, (3, 4))
# B = np.random.randint(1, 10, (4, 2))

# C = A @ B

# print("A:\n", A)
# print("\nB:\n", B)
# print("\nA @ B =\n", C)



# numpy array copy vs view

A=np.array([1,2,3,4,5])

x=A.copy()
x[3]=20
A[1]=45



print(x)
print(A)

x=A.view
# x[3]=50
A[2]=10



print(x)
print(A)

