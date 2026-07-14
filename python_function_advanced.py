# def double(num):
#     return num * num
#
# output = double(2)
# print(output)

# double = lambda num : num *num
# print(double(2))

import pandas as pd

my_data = {"Name": ["Dhoni","Ashwin","Rohit"],
           "Salary":[5000,6000,7000]}

df = pd.DataFrame(my_data)
print(df)
print(type(df))
print("after conversion")

df['Bonus'] = df['Salary'].apply(lambda a: a + 1000)
print(df)

print("after condition check")

df["Bonus_Category"] = df['Salary'].apply(lambda x:"High" if x>=6000 else "Normal")
print(df)

# df["Final_Benefits"] = df.apply(lambda x: x['Salary'] + x['Bonus'], axis=1)
# print(df)

# df["Final_Benefits"] = df.map(lambda x: x['Salary'] + x['Bonus'], axis=1)
# print(df)

# df['Bonus'] = df['Salary'].map(lambda a: a + 1000)
# print(df)
