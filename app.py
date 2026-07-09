from flask import Flask, render_template, request, redirect, url_for
import pickle
import pandas as pd
import sys
import os

# Link backend pathways clearly to find src directory files
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))
from feature_extraction import extract_features

app = Flask(__name__)

# Safely load the binary model artifact
with open('models/phishing_model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_url = request.form.get('url', '').strip()
    if not user_url:
        return redirect(url_for('home'))

    # Process input URL through the 8-feature layout
    features = extract_features(user_url)
    features_df = pd.DataFrame([features])
    
    # Predict using the saved pickle model
    prediction_code = int(model.predict(features_df)[0])
    probability = float(model.predict_proba(features_df)[0][prediction_code] * 100)
    
    verdict = "Phishing" if prediction_code == 1 else "Safe"

    return render_template(
        'result.html',
        url=user_url,
        prediction=verdict,
        confidence=round(probability, 2),
        metrics=features
    )

if __name__ == '__main__':
    app.run(debug=True)