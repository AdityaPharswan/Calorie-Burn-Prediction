import streamlit as st
import numpy as np
import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split


# Page Config
st.set_page_config(
    page_title="Calorie Burn Predictor",
    layout="centered"
)


# -------------------- CSS --------------------
st.markdown("""
<style>

/* Coffee Color Palette */
:root {
    --dark-burgundy: #561C24;
    --medium-burgundy: #6D2932;
    --beige: #C7B7A3;
    --light-cream: #E8D8C4;
}

body {
    background-color: #E8D8C4;
}

.main {
    background-color: #E8D8C4;
    padding: 2rem;
}

/* Typography */
h1 {
    color: #561C24;
    font-weight: 700;
    text-align: center;
}

h2, h3 {
    color: #6D2932;
    font-weight: 600;
}

.stMarkdown p {
    color: #561C24;
}

label {
    color: #561C24 !important;
    font-weight: 500 !important;
}

/* Input container styling */
.stNumberInput, .stSelectbox {
    margin-bottom: 1rem;
}

/* Input field styling */
.stNumberInput > div > div > input,
.stSelectbox > div > div > select {
    background-color: #ffffff;
    border: 2px solid #C7B7A3;
    border-radius: 8px;
    padding: 12px;
    color: #561C24;
    font-weight: 500;
}

.stNumberInput > div > div > input:focus,
.stSelectbox > div > div > select:focus {
    border-color: #6D2932;
    box-shadow: 0 0 0 3px rgba(109, 41, 50, 0.1);
    outline: none;
}

/* Button styling */
.stButton > button {
    background-color: #561C24;
    color: #E8D8C4;
    border-radius: 8px;
    padding: 14px 28px;
    border: none;
    font-size: 16px;
    font-weight: 600;
    width: 100%;
    transition: all 0.3s ease;
    letter-spacing: 0.5px;
}

.stButton > button:hover {
    background-color: #6D2932;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(86, 28, 36, 0.3);
}

/* Result box styling */
.result-box {
    background: linear-gradient(135deg, #561C24 0%, #6D2932 100%);
    color: #E8D8C4;
    padding: 35px;
    border-radius: 12px;
    text-align: center;
    margin: 30px 0;
    font-size: 18px;
    box-shadow: 0 6px 20px rgba(86, 28, 36, 0.25);
}

.result-box strong {
    font-size: 36px;
    font-weight: 700;
    color: #ffffff;
}

/* Metric styling */
[data-testid="stMetricValue"] {
    font-size: 1.8rem;
    font-weight: 700;
    color: #561C24;
}

[data-testid="stMetricLabel"] {
    font-size: 0.85rem;
    color: #6D2932;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Metric container */
[data-testid="metric-container"] {
    background-color: #ffffff;
    padding: 15px;
    border-radius: 8px;
    border: 2px solid #C7B7A3;
}

/* Expander styling */
[data-testid="stExpander"] {
    background-color: #ffffff;
    border: 2px solid #C7B7A3;
    border-radius: 8px;
}

.streamlit-expanderHeader {
    background-color: #C7B7A3;
    color: #561C24;
    border-radius: 8px;
    font-weight: 600;
}

.streamlit-expanderHeader:hover {
    background-color: #6D2932;
    color: #E8D8C4;
}

/* DataFrame styling */
[data-testid="stDataFrame"] {
    background-color: #ffffff;
    border: 2px solid #C7B7A3;
    border-radius: 8px;
}

/* Divider */
hr {
    margin: 2.5rem 0;
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, #C7B7A3, transparent);
}

/* Footer styling */
.footer {
    text-align: center;
    color: #6D2932;
    margin-top: 50px;
    font-size: 14px;
    padding: 20px 0;
    font-weight: 500;
}

/* Scrollbar styling */
::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-track {
    background: #E8D8C4;
}

::-webkit-scrollbar-thumb {
    background: #C7B7A3;
    border-radius: 5px;
}

::-webkit-scrollbar-thumb:hover {
    background: #6D2932;
}

</style>
""", unsafe_allow_html=True)


# -------------------- Data Loading --------------------
@st.cache_data
def load_data():
    try:
        calories = pd.read_csv("calories.csv")
        exercise = pd.read_csv("exercise.csv")

        data = pd.concat([exercise, calories["Calories"]], axis=1)

        data.replace({"Gender": {"male": 0, "female": 1}}, inplace=True)

        return data
    except FileNotFoundError as e:
        st.error(f"Error: Could not find data files. Please ensure 'calories.csv' and 'exercise.csv' are in the app directory.")
        st.stop()
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.stop()


# -------------------- Model Training --------------------
@st.cache_resource
def train_model(data):
    try:
        X = data.drop(columns=["User_ID", "Calories"])
        y = data["Calories"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        model = XGBRegressor()

        model.fit(X_train, y_train)

        return model
    except Exception as e:
        st.error(f"Error training model: {str(e)}")
        st.stop()


# -------------------- Main App --------------------
def main():

    st.title("Calorie Burn Predictor")
    st.write("Predict calories burned using Machine Learning")

    st.divider()


    # Load Data
    data = load_data()
    model = train_model(data)


    # ---------------- Input Section ----------------
    st.subheader("Enter Your Details")

    gender = st.selectbox("Gender", ["Male", "Female"])
    gender_num = 0 if gender == "Male" else 1

    age = st.number_input("Age", 10, 100, 25)

    height = st.number_input("Height (cm)", 120.0, 230.0, 170.0)

    weight = st.number_input("Weight (kg)", 30.0, 200.0, 70.0)

    duration = st.number_input("Exercise Duration (min)", 1.0, 300.0, 30.0)

    heart_rate = st.number_input("Heart Rate (bpm)", 60, 200, 100)

    body_temp = st.number_input("Body Temperature (°C)", 36.0, 42.0, 38.0)

    st.divider()


    # ---------------- Prediction ----------------
    if st.button("Predict Calories"):

        input_data = np.array([[
            gender_num,
            age,
            height,
            weight,
            duration,
            heart_rate,
            body_temp
        ]])

        prediction = model.predict(input_data)[0]

        st.markdown(
            f"""
            <div class='result-box'>
            Predicted Calories Burned <br><br>
            <strong>{prediction:.2f} kcal</strong>
            </div>
            """,
            unsafe_allow_html=True
        )


        st.subheader("Session Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Duration", f"{duration} min")
        col2.metric("Heart Rate", f"{heart_rate} bpm")
        col3.metric("Calories / min", f"{prediction/duration:.2f}")


    # ---------------- Dataset Preview ----------------
    with st.expander("View Sample Dataset"):
        st.dataframe(data.head(10))


    # ---------------- Footer ----------------
    st.markdown("""
    <div class="footer">
    Built with Streamlit and XGBoost | 2026
    </div>
    """, unsafe_allow_html=True)



if __name__ == "__main__":
    main()
