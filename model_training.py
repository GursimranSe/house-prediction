import os
import pickle
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression

# 1. Load the dataset
data = fetch_california_housing(as_frame=True)
# We'll use 3 features: Median Income, Avg Rooms, and Avg Occupancy
X = data.frame[['MedInc', 'AveRooms', 'AveOccup']]
y = data.target

# 2. Train the model
model = LinearRegression()
model.fit(X, y)

# 3. Create a 'model' folder and save the trained model
os.makedirs('model', exist_ok=True)
with open('model/linear_regression_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved to model/linear_regression_model.pkl")