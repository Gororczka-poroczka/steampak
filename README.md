# steampak
# 🎮 Steam Hit Predictor

A Machine Learning web application that predicts the potential success (total number of reviews) of a Steam game based on its genre, price, and target platform.

## 🚀 Tech Stack
* **Language:** Python
* **Machine Learning:** XGBoost, Scikit-learn, Pandas, Numpy
* **Frontend / Web:** Streamlit

## 💼 Business Value
This tool is designed to help Indie Developers and Publishers:
* **Optimize Pricing:** Test different price points to see how it affects market traction.
* **Market Research:** Understand which genre combinations are currently generating the most buzz on Steam.
* **Data-Driven Decisions:** Move away from guessing and use historical Steam data to evaluate a game's potential.

## 🧠 How it works
The model was trained on a dataset of over 100,000 Steam games. It uses a custom data pipeline with `ColumnTransformer` and `OrdinalEncoder` to handle categorical features, and an `XGBRegressor` to predict the log-transformed number of reviews. 
The web interface is built using `Streamlit`, allowing users to interact with the trained model in real-time without writing any code.

## 🛠️ How to run locally
1. Clone this repository.
2. Install the required packages: `pip install -r requirements.txt`
3. Run the Streamlit app: `streamlit run app.py`
