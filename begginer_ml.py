import numpy as np
import pandas as pd
import math
import datetime as dt
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine, load_breast_cancer, fetch_california_housing
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from ucimlrepo import fetch_ucirepo 

# -- Wine --
wine = load_wine()
df =pd.DataFrame(data=wine.data, columns=wine.feature_names)
#df['label'] = wine.target
print(df.head())
#print(df.columns)




# -- Breast cancer --
#X,y = load_breast_cancer(return_X_y=True,as_frame=True)
#print(df_bc.index())
#print(X.columns)
#print(type(y))
#data = {'Target' : y.tolist()}
#y_pd = pd.DataFrame(data)
#print(y_pd[y_pd['Target']==1])
#print(y[y['target']==1])
#df['label'] = breast_cancer.target

# -- California housing --
#X,y = fetch_california_housing(return_X_y=True,as_frame=True)
#print(X.head())
#print(len(X))
#print(len(X.columns))