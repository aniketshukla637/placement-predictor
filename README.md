# 🎓 Placement Predictor

Ek Machine Learning based web app jo student ka CGPA aur IQ dekh kar predict karta hai ki placement hone ka chance kitna hai.

## 🔍 Features
- Logistic Regression model se prediction
- CGPA aur IQ input lekar real-time placement probability nikalta hai
- Streamlit se banaya gaya interactive web interface

## 🛠️ Tech Stack
- Python
- Scikit-learn (Logistic Regression, StandardScaler)
- Streamlit (Web App Framework)
- Pandas, NumPy

## ▶️ How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app_streamlit.py`


## 🚀 Live Demo
[Yaha apna Streamlit deployed link daalna]

## 📊 How it Works
1. Dataset (CGPA, IQ, Placement status) pe model train kiya gaya
2. StandardScaler se input values scale ki gayi
3. Logistic Regression model probability predict karta hai
4. Streamlit UI se user apna CGPA aur IQ daal kar instant result dekh sakta hai

## ⚙️ Run Locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`

## 👤 Author
Aniket — B.Tech CSE (AI), BBDU Lucknow
