import streamlit as st
import pickle
import pandas as pd

# Load the model
model = pickle.load(open("models/model.pkl", "rb"))

st.title("House Price Prediction")

# The model was trained on 6 specific features. We need inputs for all of them!
overall_qual = st.slider("Overall Quality", 1, 10, 5)
gr_liv_area = st.number_input("Living Area (sq ft)", value=1500)
garage_cars = st.slider("Garage Cars", 0, 4, 2)
total_bsmt_sf = st.number_input("Total Basement Area (sq ft)", value=1000)
full_bath = st.slider("Full Bathrooms", 0, 4, 2)
year_built = st.number_input("Year Built", value=2000)

# Create a DataFrame so the column names match exactly what the model expects
input_data = pd.DataFrame([[
    overall_qual, 
    gr_liv_area, 
    garage_cars, 
    total_bsmt_sf, 
    full_bath, 
    year_built
]], columns=['OverallQual', 'GrLivArea', 'GarageCars', 'TotalBsmtSF', 'FullBath', 'YearBuilt'])

prediction = model.predict(input_data)

st.write(f"### Predicted Price: ${prediction[0]:,.2f}")