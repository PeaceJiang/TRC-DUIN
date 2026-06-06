import pandas as pd
import numpy as np
from geodetector import GeoDetector

# read data
df = pd.read_excel("GDP of non-rich cities-China City Statistical Yearbook(2021).xlsx")

# delete rows with missing values
print("valid data:", len(df))

# log transformation of GDP to reduce the influence of extreme values
df["GDP_log"] = np.log(df["GDP(hundred million)"] + 1) 
print("data sample:\n", df.head())

# setting variables
gd = GeoDetector(df, y='GDP_log', factors=['Clusters'])

factor_res = gd.factor_detector()
print("\n=====results of factor detector=====")
print(factor_res)

# result export
factor_res.to_excel("factor detector result.xlsx")
