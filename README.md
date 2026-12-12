# Salary Prediction Web App (Linear Regression)

A Streamlit application that predicts employee salary from years of experience using a scikit-learn Linear Regression model trained on `Salary_Data.xls`.

## Screenshot

![Salary Prediction App](screenshots/app_prediction.png)

## Project Structure

```text
Salary-Prediction-Frontend/
├── app.py                      # Streamlit web interface
├── Salary_prediction.ipynb     # Model training notebook
├── model.pkl                   # Trained Linear Regression model
├── Salary_Data.xls             # Source dataset
├── requirements.txt
└── README.md
```

## Running Locally

```bash
git clone https://github.com/WardaAhad/Salary-Prediction-Frontend.git
cd Salary-Prediction-Frontend
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.
