import pandas as pd
import numpy as np


# data = np.random.normal(0,1,100)
#
# df = pd.DataFrame({"Normal_Dist_Data":data})
#
# print(df)
#
# print(df.describe())

data1 = np.random.uniform(10,20,100)

df1 = pd.DataFrame({"UniForm_Dist_Data":data1})

print(df1)

print(df1.describe())