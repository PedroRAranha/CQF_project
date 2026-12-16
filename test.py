import numpy as np
import pandas as pd
import math
import datetime as dt
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from ucimlrepo import fetch_ucirepo 

# ---- VIA UCI REPO ----  
# fetch dataset 
#iris = fetch_ucirepo(id=53)
# data (as pandas dataframes) 
#X = iris.data.features
#print(X.head())
#y = iris.data.targets 
#print(type(y))
# metadata 
#print(iris.metadata) 
# variable information 
#print(iris.variables) 

# ---- LOCAL FILE ----
path = 'archive/Iris.csv'
df_iris = pd.read_csv(path)
X = df_iris[['SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']]
y = df_iris[['Species']]

scaler = StandardScaler()
X_train, X_test, y_train, y_test  = train_test_split(X, y, test_size=0.33, random_state=42, stratify=y)
X_scaled = scaler.fit_transform(X)
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.fit_transform(X_test)
#print(y_test['Species'].values.tolist())

# ---- KNN ----
cv_scores = []
k_range = range(1,30)
for k in k_range:
    modelKNN = KNeighborsClassifier(n_neighbors=k)
    scores = cross_val_score(modelKNN, X_scaled, y.to_numpy().ravel(), cv=5, scoring='accuracy')
    cv_scores.append(scores.mean())

k_max = k_range[np.argmax(cv_scores)]
print(f'Maximum K: {k_max}, CV Accuracy: {max(cv_scores):.4f}')
#plt.plot(k_range,cv_scores,'o')
#plt.show()
modelKNN = KNeighborsClassifier(n_neighbors=30)
modelKNN.fit(X_train_scaled,y_train.to_numpy().ravel())
y_predicted = modelKNN.predict(X_test_scaled)
y_results = pd.DataFrame(data=y_predicted,
                         columns=['Predicted'])
data = {
    'Real': y_test['Species'].values.tolist(),
    'Predicted': y_results['Predicted'].values.tolist()
}
sametable = pd.DataFrame(data)
sametable['Check'] = (sametable['Real'] == sametable['Predicted'])
print(f'Accuracy: {accuracy_score(y_test,y_predicted):.2f}')
print(confusion_matrix(y_test,y_results))
print(classification_report(y_test,y_predicted))


#spath_profit = f'C:/Users/prapn/OneDrive/Documents/rates_b3_poly/profit_feeder.xlsm'
#df = pd.read_excel(spath_profit, sheet_name='macro_data', engine='openpyxl')
#print(date_example)
#date_example = df_datas.iloc[1]
#date_example = dt.datetime.strptime(date_example, '%d/%m/%Y')
#date_example3 = dt.datetime(year=2026, month=12, day=13, hour=14, minute=0, second=0)
#date_example_delta = date_example - date_example3
#print(date_example_delta.total_seconds())

# ---- Random Forest ----
n_tree = 100
modelRF = RandomForestClassifier(n_estimators=n_tree, max_depth=5, random_state=42)
modelRF.fit(X_train,y_train.to_numpy().ravel())
y_pred = modelRF.predict(X_test)
print(f'Accuracy: {accuracy_score(y_test,y_pred):.2f}')
print(confusion_matrix(y_test,y_pred))
print(classification_report(y_test,y_pred))