 # app.py

# Importing essential libraries
from flask import Flask, render_template, request
import pickle
import numpy as np

# Load the Random Forest Regression model
filename = r'random_forest_regression_model.pkl'
classifier = pickle.load(open(filename, 'rb'))

app = Flask(__name__)

# Function to map PM2.5 value to Air Quality and Health Impact
def map_air_quality(pm25):
    if 0 <= pm25 <= 30:
        return "Good", "Safe"
    elif 31 <= pm25 <= 60:
        return "Satisfactory", "Minor discomfort"
    elif 61 <= pm25 <= 90:
        return "Moderate", "Breathing issues possible"
    elif 91 <= pm25 <= 120:
        return "Poor", "Harmful for sensitive groups"
    else:
        return "Very Poor", "Hazardous to health"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get input values from form
        t = float(request.form['T'])
        tm = float(request.form['TM'])
        tmm = float(request.form['Tm'])
        slp = float(request.form['SLP'])
        h = float(request.form['H'])
        vv = float(request.form['VV'])
        v = float(request.form['V'])
        vm = float(request.form['VM'])
        
        # Prepare data for model
        data = np.array([[t, tm, tmm, slp, h, vv, v, vm]])
        pm25_prediction = classifier.predict(data)[0]  # get scalar value
        
        # Map PM2.5 to Air Quality and Health Impact
        air_quality, health_impact = map_air_quality(pm25_prediction)
        
        # Create a result string
        result_text = (
            f"Predicted PM2.5: {pm25_prediction:.2f} µg/m³<br>"
            f"Air Quality: {air_quality}<br>"
            f"Health Impact: {health_impact}"
        )
        
        return render_template('index.html', prediction=result_text)

if __name__ == '__main__':
    app.run(debug=True)