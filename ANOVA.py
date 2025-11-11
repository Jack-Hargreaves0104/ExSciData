from scipy.stats import f_oneway

"""
performance1 = [89, 89, 88, 78, 79]
performance2 = [93, 92, 94, 89, 88]
performance3 = [89, 88, 89, 93, 90]
performance4 = [81, 78, 81, 92, 82]
"""

# f_statistic, p_value = f_oneway(performance1, performance2, performance3, performance4)

# A common threshold for significance is 0.05 
    # If p < 0.05, we reject the null hypothesis(at least one group mean is different)
    # If p >= 0.05, we fail to reject the null hypothesis(no significant difference)