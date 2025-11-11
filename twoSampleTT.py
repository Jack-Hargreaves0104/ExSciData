import numpy as np
from scipy import stats

# Load data
data_group1 = np.array([14, 15, 15, 16, 13, 8, 14, 17, 16, 14])
data_group2 = np.array([15, 17, 14, 17, 14, 8, 12, 19, 19, 14])

# Check variance
var1 = np.var(data_group1)
var2 = np.var(data_group2)

# Test for equal variances
t_stat, p_value = stats.ttest_ind(data_group1, data_group2, equal_var=True)

# Test for unequal variances (Welch's t-test)
t_stat_welch, p_value_welch = stats.ttest_ind(data_group1, data_group2, equal_var=False)

# Print results
print(f"T-statistic: {t_stat}, P-value: {p_value}")
print(f"Welch's T-statistic: {t_stat_welch}, P-value: {p_value_welch}")