import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create a NON-NORMAL population (exponential distribution)
np.random.seed(42)  # for reproducibility
population = np.random.exponential(scale=2, size=10000)

# Step 2: Draw multiple samples and compute their means
sample_size = 30
num_samples = 1000
sample_means = []

for i in range(num_samples):
    sample = np.random.choice(population, size=sample_size)
    sample_mean = np.mean(sample)
    sample_means.append(sample_mean)

# Step 3: Plot results

plt.figure(figsize=(12,5))

# Plot original population distribution
plt.subplot(1, 2, 1)
plt.hist(population, bins=50)
plt.title("Original Population (Skewed Distribution)")
plt.xlabel("Value")
plt.ylabel("Frequency")

# Plot sample means distribution
plt.subplot(1, 2, 2)
plt.hist(sample_means, bins=30)
plt.title("Sample Means (Normal Distribution - CLT)")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()

# Step 4: Print statistics
print("Population Mean:", np.mean(population))
print("Mean of Sample Means:", np.mean(sample_means))
print("Population Std Dev:", np.std(population))
print("Std Dev of Sample Means:", np.std(sample_means))
print("Expected Std Error:", np.std(population) / np.sqrt(sample_size))