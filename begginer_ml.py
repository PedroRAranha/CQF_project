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

wine = load_wine()
df =pd.DataFrame(data=wine.data, columns=wine.feature_names)
df['label'] = wine.target
df.head()