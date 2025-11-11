import numpy as np
from scipy.stats import ttest_1samp

# Load data
data = np.loadtxt('data.txt')

# Hypothesized mean
hypothesized_value = 50

# Perform one-sample t-test
t_statistic, p_value = ttest_1samp(data, hypothesized_value)

# Print results
print(f'T-statistic: {t_statistic}, P-value: {p_value}')
if p_value < 0.05:
    print('Reject Null Hypothesis')
else:
    print('Fail to Reject Null Hypothesis')