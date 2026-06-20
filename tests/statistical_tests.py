###########################TESTING PHASE##############################

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chisquare
from statsmodels.tsa.stattools import acf


# 1. Load RNG data


with open("rng_output.bin", "rb") as f:
    y = np.frombuffer(f.read(), dtype=np.uint8)

print("Total samples:", len(y))


# 2. Chi-Square Test (Uniformity)

counts, _ = np.histogram(y, bins=np.arange(101))  # 100 bins for 0–99
chi2, p_val = chisquare(counts)

print("\nChi-Square Test:")
print("Chi2 statistic =", chi2)
print("p-value =", p_val)
if p_val > 0.05:
    print("Pass: Distribution looks uniform")
else:
    print("Fail: Distribution not uniform")

# Plot histogram
plt.figure(figsize=(8,5))
plt.bar(range(100), counts, edgecolor='black')
plt.title("Histogram of RNG Output (0–99)")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.grid(True, alpha=0.3)
plt.show()


# 3. Autocorrelation Test

lags = 50  # test first 50 lags
acf_vals = acf(y, nlags=lags, fft=True)

plt.figure(figsize=(8,5))
plt.stem(range(lags+1), acf_vals)  # removed use_line_collection
plt.axhline(y=0, color='black')
plt.axhline(y=2/np.sqrt(len(y)), color='red', linestyle='--')   # upper conf
plt.axhline(y=-2/np.sqrt(len(y)), color='red', linestyle='--')  # lower conf
plt.title("Autocorrelation Test")
plt.xlabel("Lag")
plt.ylabel("Correlation")
plt.show()

print("\nAutocorrelation values (first 10 lags):", acf_vals[:10])


# 4. Lag-1 Scatter Plot

plt.figure(figsize=(6,6))
plt.scatter(y[:-1], y[1:], alpha=0.5, s=5)
plt.title("Lag-1 Scatter Plot")
plt.xlabel("y[i]")
plt.ylabel("y[i+1]")
plt.grid(True, alpha=0.3)
plt.show()


# 5. Runs Test

from statsmodels.sandbox.stats.runs import runstest_1samp

stat, p_val_runs = runstest_1samp(y - np.mean(y))
print("\nRuns Test:")
print("Statistic =", stat, "p-value =", p_val_runs)
if p_val_runs > 0.05:
    print(" Pass: Sequence looks random")
else:
    print(" Fail: Possible non-randomness")
