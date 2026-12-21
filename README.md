# Air Quality Index (AQI) Prediction System

## Project Overview

The Air Quality Index (AQI) Prediction System is a Machine Learning-based web application developed using Python and Flask. It predicts air quality based on environmental and pollutant-related data.

The application uses a trained Random Forest Regression model to generate AQI predictions through a simple and user-friendly web interface.

The main objective is to apply Machine Learning techniques to environmental data and estimate air quality levels.

## Features

- Predict Air Quality Index using Machine Learning.
- Random Forest Regression model integration.
- User-friendly web interface using Flask.
- Data preprocessing and model training.
- Historical air quality data analysis.
- Prediction through user input.

## Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML
- CSS
- Jupyter Notebook
- Pickle

## Machine Learning Model

The application uses the Random Forest Regression algorithm to predict AQI values.

The model is trained using air quality datasets and saved as a Pickle file for integration with the Flask application.

### Model Workflow

1. Collect air quality datasets.
2. Perform data preprocessing.
3. Analyze and prepare the data.
4. Train the Machine Learning model.
5. Evaluate model performance.
6. Save the trained model.
7. Integrate the model with Flask.
8. Generate predictions through the web interface.

## Project Structure

```text
Air-Quality-Prediction-System/
|
|-- Data/
|   |-- AQI/
|   |-- Html_Data/
|   |-- Real-Data/
|
|-- templates/
|   |-- index.html
|
|-- app.py
|-- traning.py
|-- Extract_combine.py
|-- Html_script.py
|-- Plot_AQI.py
|-- dataextractfile.py
|
|-- random_forest_regression_model.pkl
|-- randomforest.pkl
|
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Naveen-k570/AQI-Prediction-System.git
```

### 2. Navigate to the Project Directory

```bash
cd AQI-Prediction-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000/
```

## Model Performance

The project development reported the following results:

- Prediction accuracy: 85%
- Processing time reduction: 40%
- Performance improvement: 30%

Note: These are project-reported figures. The evaluation metrics and experimental baselines should be documented for accurate interpretation.

## Future Enhancements

- Integrate real-time air quality data through external APIs.
- Improve prediction performance using additional datasets.
- Add interactive AQI visualizations.
- Deploy the application to a cloud platform.
- Develop a responsive mobile-friendly interface.

## Developer

Naveen Kosinapogu

Computer Science and Engineering Graduate

GitHub: https://github.com/Naveen-k570