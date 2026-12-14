import numpy as np
import pandas as pd
#from sklearn.multiclass import KNN
import datetime as dt
spath_profit = f'C:/Users/prapn/OneDrive/Documents/rates_b3_poly/profit_feeder.xlsm'

#df = pd.read_csv(spath_profit)
df = pd.read_excel(spath_profit, sheet_name='macro_data', engine='openpyxl')
df_datas = df['Data']

date_example = df_datas.iloc[1]
date_example = df_datas.iloc[1]
date_example = dt.datetime.strptime(date_example, '%d/%m/%Y')


print(type(date_example))
print(date_example.day)
#print(df_datas.dtype)
#print(df_datas[0])