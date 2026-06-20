#############################PLOTS#####################################

import matplotlib.pyplot as plt

# Read raw bytes from the file
with open("rng_output.bin", "rb") as f:
    data = f.read()

# Convert to list of integers (0–99)
numbers = [b % 100 for b in data]  # Map bytes to 0–99 range

# Optional: limit to 100000 for scatter plot
x = list(range(len(numbers[:100000])))
y = numbers[:100000]

plt.figure(figsize=(10, 5))
plt.scatter(x, y, s=5)
plt.title("Scatter Plot from .bin RNG Output (0–99)")
plt.xlabel("Index")
plt.ylabel("Value (0–99)")
plt.grid(True)
plt.tight_layout()
plt.show()


#############################PLOTS#####################################


import matplotlib.pyplot as plt

plt.hist(y, bins=range(0, 101), edgecolor='black')
plt.title("Histogram of RNG Output (0–99)")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.grid(True)
plt.tight_layout()
plt.show()
