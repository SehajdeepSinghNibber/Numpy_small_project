import numpy as np

numbers = np.array([10,20,30,40,50])    

print(numbers)

numbers = np.array([10, 20, 30])

print(numbers * 2)

# 1D Array
a = np.array([1, 2, 3, 4])

# 2D Array
b = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# 3D Array

c = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(c)

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)

a = np.zeros((3, 3))

print(a)

a = np.ones((3, 3))

print(a)

a = np.arange(1,10) # adds array elements 1-9 not 10

print(a)

a = np.linspace(0,10,5)

print(a)

a = np.full((2,3),7) # 2 rows, 3 columns all 7

print(a)

a = np.array([10,20,30,40,50])

print(a[0])
print(a[-1])
print(a[2])

print(a[1:4])

a = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(a[0,1])
print(a[2,2])
print(a[1,2])

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)

print(np.sqrt(a))
print(np.log(a))
print(np.exp(a))

a = np.array([-30.8,45.45,-90.78])

print(np.sin(a))
print(np.abs(a))

print(np.pi)

numbers = np.array([10, 20, 30, 40, 50])

print(np.sum(numbers))
print(np.mean(numbers))
print(np.median(numbers))
print(np.max(numbers))
print(np.min(numbers))
print(np.std(numbers))
print(np.var(numbers))

a = np.arange(1,7)
print(a)

b = a.reshape(2, 3)

print(b)

b = a.reshape(3, 2)

print(b)

print(b.T) # T does the transpose

print(b.flatten())

a = np.array([
    [1, 2],
    [3, 4]
])

print(a.T)

marks = np.array([45, 78, 90, 32, 65, 88])

print(marks > 60)

passed = marks[marks > 60]

print(passed)

print(marks[(marks > 60) & (marks < 90)])

a = np.array([10, 20, 30])

print(a + 5)

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = np.array([10, 20, 30])

print(a + b)

c = np.random.rand(3, 3) # 3 rows and 3 columns. numbers between 0 to 1

print(c)

print(np.random.rand(2, 2))  # 2 rows, 2 columns
print(np.random.rand(4, 3))  # 4 rows, 3 columns
print(np.random.rand(5))     # 5 random numbers in 1D

print(np.random.randint(1, 10, (3, 3))) # 3 rows and 3 columns. numbers between 1 to 10

print(np.random.randint(1, 100, size=10)) # 1D Array numbers between 1 to 100

print(np.random.normal(0, 1, 100)) # It generates random numbers that follow a bell-shaped statistical distribution. Mean = 0 Standard deviation = 1, 100 = Number of values

np.random.seed(42)

numbers = np.random.normal(0, 1, 100)

print(numbers)

a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])

print(np.dot(a, b))
print(a @ b ) # same as np.dot

np.linalg.det(a)       # Determinant
np.linalg.inv(a)       # Inverse
np.linalg.eig(a)       # Eigenvalues and eigenvectors
np.linalg.norm(a)      # Matrix norm

a = np.array([1, 2])
b = np.array([3, 4])

print(np.concatenate((a, b)))

print(np.vstack((a, b)))  # Vertical stacking
print(np.hstack((a, b)))  # Horizontal stacking

a = np.array([1, 2, 3, 4, 5, 6])

print(np.split(a, 3))

a = np.array([40, 10, 50, 20, 30])

np.sort(a)

np.argmax(a)          # Index of largest element
np.argmin(a)          # Index of smallest element
np.where(a > 25)      # Indices where condition is true
np.unique(a)          # Unique values

a = np.array([10, 20, 30])

np.save("data.npy", a)

data = np.load("data.npy")

np.savetxt("data.csv", a, delimiter=",")

data = np.loadtxt("data.csv", delimiter=",")

