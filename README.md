# 🚗 Car Price Predictor (Machine Learning + Streamlit App)

A machine learning web application that predicts the price of used cars based on features such as brand, model, year, kilometers driven, and fuel type.
The model is trained using Linear Regression and integrated into an interactive Streamlit frontend.

## 📌 Features

- Predict car prices instantly using ML
- Clean and simple Streamlit UI
- Handles unseen categories using OneHotEncoder (handle_unknown='ignore')
- Fully reproducible ML training notebook
- Organized and production-ready project structure

## 📁 Project Structure

```text
car-price-predictor/
│
├── README.md
├── requirements.txt
├── app.py                     # Streamlit frontend
│
├── model/
│   └── LinearRegressionModel.pkl
│
├── data/
│   └── quikr_car.csv
│
└── notebook/
    └── model_training.ipynb   # Jupyter notebook used for model training
```

## 🚀 Run Locally

1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

2️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

Your app will open automatically at: `http://localhost:8501/`

## 📸 Output Example

![Car Price Predictor Output](image.png)

## 🧠 Model Details

**Algorithm:** Linear Regression

**Preprocessing:**

- OneHotEncoder (with handle_unknown='ignore')
- Numerical passthrough for year and kms

**Pipeline:**

- Encodes categorical features
- Passes numerical features
- Trains a regression model

**Dataset:** Cleaned Quikr Used Cars Dataset

## 🛠 Technologies Used

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Model | Scikit-Learn (Linear Regression) |
| Data Handling | Pandas, NumPy |
| Training | Jupyter Notebook |
| Language | Python 3 |
