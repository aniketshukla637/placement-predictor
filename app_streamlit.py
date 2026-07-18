import streamlit as st
import pickle

# Page config
st.set_page_config(page_title="Placement Predictor", page_icon="🎓", layout="centered")

# Load trained model and scaler
model = pickle.load(open('placement_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# Title + Intro
st.title("🎓 Placement Prediction System")
st.markdown("Welcome! Enter student details below to check placement chances.")

# Inputs in columns
col1, col2 = st.columns(2)
with col1:
    cgpa = st.number_input("Student CGPA:", min_value=0.0, max_value=10.0, step=0.1, key="cgpa_input")
with col2:
    iq = st.number_input("Student IQ Level:", min_value=0.0, max_value=200.0, step=1.0, key="iq_input")

# Predict button + Result
if st.button("🔮 Predict Placement"):
    # scale only cgpa and iq
    scaled = scaler.transform([[cgpa, iq]])
    result = model.predict(scaled)
    if result[0] == 1:
        st.success("🎉 Student is likely to be placed!")
    else:
        st.error("⚠️ Student may not be placed.")

# Optional CSS styling
st.markdown("""
    <style>
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

