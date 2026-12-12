
import joblib

from feature_extraction import extract_features

# Load trained model
model = joblib.load("phishing_model.pkl")

print("=" * 50)
print("       PHISHING EMAIL DETECTOR")
print("=" * 50)

email = input("\nPaste email content: ")

# Extract features
processed_email = extract_features(email)

# Predict
prediction = model.predict([processed_email])[0]

print("\nEmail Analysis Result")
print("-" * 30)

if prediction == "Phishing":
    print("[WARNING] PHISHING EMAIL DETECTED!")
else:
    print("[INFO] CLASSIFIED AS SAFE")

print("\nPrediction:", prediction)
print("=" * 50)
