import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
import os
from feature_extraction import extract_features

print("Step 1: Reading the Hassaan Mustafavi Kaggle dataset...")
csv_path = os.path.join('..', 'data', 'phishing_urls.csv')
# Pulling a sample of 50,000 mixed rows for quick training
df = pd.read_csv(csv_path).sample(50000, random_state=42)

print("\n--- Diagnostic Label Verification ---")
print(df['type'].value_counts())
print("-------------------------------------\n")

print("Step 2: Running 8-feature extraction pipeline...")
feature_list = df['url'].apply(extract_features).tolist() 
X = pd.DataFrame(feature_list)

# Map dataset text values: legitimate -> 0 (Safe), phishing -> 1 (Malicious)
y = df['type'].map({'legitimate': 0, 'phishing': 1}) 

print("Step 3: Training Random Forest Classifier...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save the trained model binary artifact
os.makedirs(os.path.join('..', 'models'), exist_ok=True)
model_path = os.path.join('..', 'models', 'phishing_model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print("\nSuccess! Saved trained model as: models/phishing_model.pkl")