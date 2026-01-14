from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np
import os 

#Define the input schema
class HouseFeatures(BaseModel):
    MedInc:float
    AveRooms:float
    AveOccup:float

app=FastAPI(title='House Price prediction API page  Welcome U All')

#Load the model on startup
MODEL_PATH='model/linear_regression_model.pkl'
with open(MODEL_PATH,'rb') as f:
    model=pickle.load(f)

@app.get("/")
def read_root():
    return {"Message":"Welcome to HOUSE PRICE PRedictIon API"}

@app.post('/predict')
def predict_proce(feature:HouseFeatures):
    # Prepare data for prediction
    data=np.array([[feature.MedInc,feature.AveRooms,feature.AveOccup]])
    prediction=model.predict(data)
    return {"Prediction_price_unit":float(prediction[0])}

