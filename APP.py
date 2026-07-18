from flask import Flask, request, jsonify
import pickle

# Load trained model and scaler
model = pickle.load(open('placement_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Placement Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    scaled = scaler.transform([data['features']])
    result = model.predict(scaled)
    return jsonify({'prediction': int(result[0])})

if __name__ == '__main__':
    app.run(debug=True)
