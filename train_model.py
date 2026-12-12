
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from feature_extraction import extract_features

# Load dataset
data = pd.read_csv("sample_emails.csv")

# Validate dataset
required_columns = {"email_text", "label"}

if not required_columns.issubset(data.columns):
    raise ValueError(
        "Dataset must contain email_text and label columns."
    )

data = data.dropna(subset=["email_text", "label"])

data["label"] = data["label"].str.strip().str.title()

if not set(data["label"].unique()).issubset(
    {"Phishing", "Safe"}
):
    raise ValueError("Labels must be Phishing or Safe.")

if data["label"].nunique() != 2:
    raise ValueError("Dataset needs both classes.")

# Prepare features
X = data["email_text"].apply(extract_features)
y = data["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create ML pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=10000
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])

# Train model
print("Training phishing detection model...")

model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["Phishing", "Safe"]
))

# Save trained model
joblib.dump(model, "phishing_model.pkl")

print("\nModel saved as phishing_model.pkl")
