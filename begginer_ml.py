import numpy as np
import pandas as pd
import math
import datetime as dt
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine, load_breast_cancer, fetch_california_housing
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.decomposition import PCA
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from ucimlrepo import fetch_ucirepo 

### -- Wine --
# wine = load_wine()
# X, y = load_wine(return_X_y=True, as_frame=True)
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.8, random_state=42)
# scaler = StandardScaler()
# X_scaled = scaler.fit_transform(X)
# X_train_scaled = scaler.fit_transform(X_train)
# X_test_scaled =scaler.fit_transform(X_test)

# -- KNeighbohrs -- 
# k_range = range(1,30)
# cv_list = []
# for i in k_range:
#     knn = KNeighborsClassifier(n_neighbors=i,weights="uniform",metric="euclidean")
#     cv = cross_val_score(knn,X_scaled,y,cv=10,scoring="accuracy")
#     cv_list.append(cv.mean())
#plt.plot(k_range,cv_list,'o')
#plt.show()
# cv_max = max(cv_list)
# k_max = k_range[cv_list.index(cv_max)]
#k_max = np.argmax(cv_list)
#k_max = k_range.index(cv_max)
#print(f'K neighbors with maximum accuracy: {k_max}. Accuracy: {cv_max:.2f}')
#using the best K to make the predictions
# knn = KNeighborsClassifier(n_neighbors=k_max,weights="uniform",metric="euclidean")
# knn.fit(X_train_scaled,y_train)
# y_pred = knn.predict(X_test_scaled)
#print(classification_report(y_test,y_pred))
#print(confusion_matrix(y_test,y_pred))

# -- RandomForest -- 
# cv_list = []
# n_tree_range = []
# for num in np.logspace(1,4,num=4,base=10):
#     n_tree_range.append(int(num))
# print(n_tree_range)
# for i in n_tree_range:
#     rfc = RandomForestClassifier(n_estimators=i,
#                                  criterion='log_loss',
#                                  max_depth=5,
#                                  bootstrap=True,
#                                  random_state=42)
#     cv = cross_val_score(rfc, X, y, cv=5,scoring="accuracy")
#     cv_list.append(cv.mean())
# fig = plt.figure()
# ax = fig.add_subplot(2,1,1)
# ax.plot(n_tree_range,cv_list,'o') #maybe put x in log scale to have even spaces
# ax.set_xscale('log')
# plt.show()
# cv_max = max(cv_list)
# n_tree_max = n_tree_range[cv_list.index(cv_max)]
# print(f'#Trees with maximum accuracy: {n_tree_max}. Accuracy: {cv_max:.2f}')
# rfc = RandomForestClassifier(n_estimators=n_tree_max,
#                                  criterion='log_loss',
#                                  max_depth=5,
#                                  bootstrap=True,
#                                  random_state=42)
# rfc.fit(X_train,y_train)
# y_pred = rfc.predict(X_test)
# print(classification_report(y_test,y_pred))
# print(confusion_matrix(y_test,y_pred))

## -- Breast cancer --
X,y = load_breast_cancer(return_X_y=True,as_frame=True)
#Data exploration
print(len(X.columns))
#print(type(y))
#data = {'Target' : y.tolist()}
#y_pd = pd.DataFrame(data)
#print(y_pd[y_pd['Target']==1])
#print(y[y['target']==1])
#df['label'] = breast_cancer.target
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, y_train, X_test, y_test = train_test_split(X,y,test_size=0.3,random_state=42)
X_train_scaled, y_train, X_test_scaled, y_test = train_test_split(X,y,test_size=0.3,random_state=42)

# -- RandomForest --
n_tree = 
rfc = RandomForestClassifier(n_estimators=n_tree,
                             criterion='log_loss',)

# -- SVM --

# -- LogisticRegression


# -- California housing --
#X,y = fetch_california_housing(return_X_y=True,as_frame=True)
#print(X.head())
#print(len(X))
#print(len(X.columns))