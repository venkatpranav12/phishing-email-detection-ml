
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import ConfusionMatrixDisplay

from feature_extraction import extract_features

data = pd.read_csv("sample_emails.csv")
data = data.dropna(subset=["email_text", "label"])
data["label"] = data["label"].str.strip().str.title()

X = data["email_text"].apply(extract_features)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

model = joblib.load("phishing_model.pkl")

predictions = model.predict(X_test)

ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    labels=["Phishing", "Safe"],
    display_labels=["Phishing", "Safe"],
    cmap="Blues"
)

plt.title("Phishing Email Detection - Confusion Matrix")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)

print("Confusion matrix saved!")
