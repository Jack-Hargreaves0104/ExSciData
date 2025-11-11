from statsmodels.multivariate.manova import MANOVA
import pandas as pd

data = pd.read_csv('data.csv')
mv = MANOVA.from_formula('dependent_var1 + dependent_var2 ~ independent_var', data=data)
print(mv.mv_test())

