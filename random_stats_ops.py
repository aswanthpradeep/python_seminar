import numpy as np

print("\n---- Random Generation & Statistics ----")

random_floats = np.random.rand(5)
print("Random Numbers:", random_floats)

random_integers = np.random.randint(10, 50, size=5)
print("Random Integers:", random_integers)

dataset = np.array([10, 20, 30, 40, 50])

print("Mean:", np.mean(dataset))
print("Median:", np.median(dataset))
print("Standard Deviation:", np.std(dataset))
