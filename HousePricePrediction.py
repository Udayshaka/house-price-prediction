# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error

# Step 2: Load Dataset
dataset = pd.read_excel("HousePricePrediction.xls")

# Step 3: Data Preprocessing
# Drop irrelevant columns
dataset.drop(['Id'], axis=1, inplace=True)

# Fill missing values
dataset['SalePrice'].fillna(dataset['SalePrice'].mean(), inplace=True)
new_dataset = dataset.dropna()

# One-Hot Encoding for categorical variables
object_cols = new_dataset.select_dtypes(include=['object']).columns
OH_encoder = OneHotEncoder(sparse=False, handle_unknown='ignore')
OH_cols = pd.DataFrame(OH_encoder.fit_transform(new_dataset[object_cols]))
OH_cols.index = new_dataset.index
OH_cols.columns = OH_encoder.get_feature_names_out()
df_final = new_dataset.drop(object_cols, axis=1)
df_final = pd.concat([df_final, OH_cols], axis=1)

# Step 4: Exploratory Data Analysis (EDA)
plt.figure(figsize=(12, 6))
sns.heatmap(df_final.corr(), cmap='BrBG', fmt='.2f', linewidths=2, annot=True)
plt.title('Correlation Heatmap')
plt.show()

# Step 5: Split Data
X = df_final.drop(['SalePrice'], axis=1)
Y = df_final['SalePrice']
X_train, X_valid, Y_train, Y_valid = train_test_split(X, Y, train_size=0.8, test_size=0.2, random_state=0)

# Step 6: Model Training
# Linear Regression
model_LR = LinearRegression()
model_LR.fit(X_train, Y_train)
Y_pred_LR = model_LR.predict(X_valid)

# Random Forest Regression
model_RFR = RandomForestRegressor(n_estimators=10)
model_RFR.fit(X_train, Y_train)
Y_pred_RFR = model_RFR.predict(X_valid)

# Support Vector Regression
model_SVR = SVR()
model_SVR.fit(X_train, Y_train)
Y_pred_SVR = model_SVR.predict(X_valid)

# Step 7: Model Evaluation
print("Linear Regression MAE:", mean_absolute_error(Y_valid, Y_pred_LR))
print("Random Forest MAE:", mean_absolute_error(Y_valid, Y_pred_RFR))
print("Support Vector Regression MAE:", mean_absolute_error(Y_valid, Y_pred_SVR))

# Step 8: Make Predictions
# Example: Predicting a new house price
# new_house = [[...]]  # Replace with actual feature values
# predicted_price = model_LR.predict(new_house)
# print("Predicted House Price:", predicted_price)