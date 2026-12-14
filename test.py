import numpy as np
import pandas as pd
#from sklearn.multiclass import KNN
import datetime as dt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

spath_profit = f'C:/Users/prapn/OneDrive/Documents/rates_b3_poly/profit_feeder.xlsm'

#df = pd.read_csv(spath_profit)
df = pd.read_excel(spath_profit, sheet_name='macro_data', engine='openpyxl')
print(df.head())
#print(df.tail())
df_datas = df['Data']

date_example = df_datas.iloc[0]
print(date_example)
date_example2 = df_datas.iloc[1]
print(date_example2)
date_example = dt.datetime.strptime(date_example, '%d/%m/%Y')
date_example2 = dt.datetime.strptime(date_example2, '%d/%m/%Y')

date_example3 = dt.datetime(year=2026, month=12, day=13, hour=14, minute=0, second=0)

date_example_delta = date_example - date_example3
print(date_example_delta.total_seconds())

print(type(date_example_delta))
#print(df_datas.dtype)
#print(df_datas[0])

n_neigh = 20
modelKNN = KNeighborsClassifier(n_neighbors=n_neigh)
n_estima = 100
modelRF = RandomForestClassifier(n_estimators=n_estima, random_state=42)
