import numpy as np

print("---- Mathematical Operations ----")

arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([1, 2, 3, 4])

print("Addition:", arr1 + arr2)
print("Subtraction:", arr1 - arr2)
print("Multiplication:", arr1 * arr2)

# Division split into 3 parts
quotient = arr1 / arr2
print("Division Step 1: arr1 =", arr1)
print("Division Step 2: arr2 =", arr2)
print("Division Step 3: Result =", quotient)
