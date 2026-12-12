# phishing-email-detection-ml
Machine learning-based phishing email detection using Python and Scikit-learn.

<div align="center">

<img src="https://www.kali.org/images/kali-dragon-icon.svg" width="115" alt="Kali Linux Dragon"/>

# 🛡️ PHISHING EMAIL DETECTION

### MACHINE LEARNING POWERED CYBERSECURITY PROJECT

**DETECT • ANALYZE • PROTECT**

An intelligent email security project developed using
Python, Scikit-learn, and Natural Language Processing
to identify potential phishing emails.

<br/>

<img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/ML-Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/Platform-Kali%20Linux-557C94?style=for-the-badge&logo=kalilinux&logoColor=white"/>
<img src="https://img.shields.io/badge/Domain-Cybersecurity-red?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Project-Machine%20Learning-success?style=for-the-badge"/>

<br/><br/>

**🔐 Think Before You Click.**

</div>

---

## 🚀 ABOUT THE PROJECT

Phishing is one of the most common cybersecurity
threats, where attackers use fraudulent emails to
steal sensitive information, credentials, and
personal data.

**Phishing Email Detection** is a machine learning
project designed to analyze email content and
identify suspicious patterns using Natural Language
Processing and Scikit-learn.

The model classifies emails into two categories:

- 🔴 **PHISHING** – Potentially fraudulent or suspicious emails.
- 🟢 **SAFE** – Emails classified as legitimate by the model.

The project demonstrates how machine learning can
support automated email threat detection.

## 🎯 PROJECT OBJECTIVES

- Detect potential phishing emails through text analysis.
- Extract useful email and URL-related features.
- Identify suspicious keywords and URL patterns.
- Train a supervised machine learning model.
- Classify emails as Phishing or Safe.
- Evaluate model performance using standard metrics.
- Visualize results through a confusion matrix.

## ⚡ KEY FEATURES

| Feature | Description |
|:---|:---|
| 📧 Email Analysis | Analyzes email text and content |
| 🔗 URL Detection | Identifies URL patterns and selected shorteners |
| 🔍 Keyword Analysis | Detects suspicious phishing-related phrases |
| 🧠 ML Classification | Logistic Regression-based prediction |
| 📊 Accuracy Evaluation | Measures classification performance |
| 📈 Confusion Matrix | Visualizes classification results |
| 💾 Model Serialization | Saves the trained model using Joblib |

## 🧠 MACHINE LEARNING WORKFLOW

```text
             EMAIL DATASET
                   |
                   v
           DATA PREPROCESSING
                   |
                   v
            FEATURE EXTRACTION
              /           \
             v             v
          TF-IDF       URL ANALYSIS
             \             /
              \           /
                   |
                   v
             MODEL TRAINING
                   |
                   v
          LOGISTIC REGRESSION
                   |
                   v
           EMAIL CLASSIFICATION
              /          \
             v            v
         PHISHING         SAFE
              \           /
                   |
                   v
            MODEL EVALUATION
                   |
                   v
             CONFUSION MATRIX
```

## 🛠️ TECHNOLOGY STACK

<div align="center">

| Technology | Application |
|:---|:---|
| 🐍 Python 3 | Core programming language |
| 🤖 Scikit-learn | Machine learning framework |
| 🐼 Pandas | Dataset processing |
| 🔎 TF-IDF | Text feature extraction |
| 🧠 Logistic Regression | Classification algorithm |
| 📊 Matplotlib | Data visualization |
| 💾 Joblib | Model saving and loading |
| 🐉 Kali Linux | Cybersecurity learning environment |

</div>

## 📂 PROJECT STRUCTURE

```text
phishing-email-detection-ml/
│
├── train_model.py
│
├── predict_email.py
│
├── feature_extraction.py
│
├── evaluation.py
│
├── requirements.txt
│
├── sample_emails.csv
│
├── data/
│   └── README.md
│
├── screenshots/
│   ├── training.png
│   ├── prediction.png
│   └── confusion_matrix.png
│
└── README.md
```

## 💻 INSTALLATION & EXECUTION

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/phishing-email-detection-ml.git
```

### 2️⃣ Navigate to Project Directory

```bash
cd phishing-email-detection-ml
```

### 3️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4️⃣ Train the Machine Learning Model

```bash
python3 train_model.py
```

### 5️⃣ Predict an Email

```bash
python3 predict_email.py
```

### 6️⃣ Evaluate Model Performance

```bash
python3 evaluation.py
```

## 📊 MODEL PERFORMANCE EVALUATION

The model is evaluated using the following metrics:

| Metric | Purpose |
|:---|:---|
| Accuracy | Overall correct predictions |
| Precision | Reliability of phishing predictions |
| Recall | Ability to identify phishing emails |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Correct and incorrect classifications |

### Confusion Matrix

| Actual / Predicted | Phishing | Safe |
|:---|:---:|:---:|
| Phishing | True Positive | False Negative |
| Safe | False Positive | True Negative |

**Important:** Actual model performance will be
calculated from the test dataset. No accuracy
percentage is claimed until the model is trained
and evaluated.

## 📸 PROJECT SCREENSHOTS

Add actual screenshots of your project execution
to the `screenshots/` folder.

<div align="center">

### Model Training

<img src="screenshots/training.png" width="85%" alt="Model Training Screenshot"/>

### Email Classification

<img src="screenshots/prediction.png" width="85%" alt="Email Prediction Screenshot"/>

### Confusion Matrix

<img src="screenshots/confusion_matrix.png" width="85%" alt="Confusion Matrix Screenshot"/>

</div>

## 🔮 FUTURE ENHANCEMENTS

- [ ] Larger and more diverse phishing email datasets
- [ ] Random Forest classification
- [ ] Naive Bayes model comparison
- [ ] Advanced URL reputation analysis
- [ ] Explainable AI integration
- [ ] Interactive web dashboard
- [ ] Email attachment security analysis
- [ ] Real-time email threat monitoring
- [ ] Advanced phishing detection techniques

## 📚 LEARNING OUTCOMES

Through this project, I explore:

- Machine Learning fundamentals
- Natural Language Processing
- Email security and phishing analysis
- Feature extraction and engineering
- Supervised learning
- Model training and testing
- Classification performance evaluation
- Cybersecurity threat detection
- Python programming and secure coding

## ⚠️ SECURITY DISCLAIMER

This project is developed strictly for educational
and cybersecurity research purposes.

Machine learning predictions are based on patterns
learned from the training dataset. A message
classified as Safe is not guaranteed to be legitimate.

Never upload confidential emails, personal data,
passwords, or sensitive attachments to public datasets.

## 👨‍💻 DEVELOPER

<div align="center">

<img src="https://www.kali.org/images/kali-dragon-icon.svg" width="65"/>

### VENKAT PRANAV RR

**Cyber Security Student | Aspiring Security Professional**

Passionate about:

🔐 Cybersecurity | 🤖 Machine Learning

🛡️ Ethical Hacking | 🔍 Threat Detection

<a href="https://github.com/YOUR_USERNAME">
<img src="https://img.shields.io/badge/GitHub-Visit%20My%20Profile-181717?style=for-the-badge&logo=github"/>
</a>

</div>

---

<div align="center">

# 🔐 THINK BEFORE YOU CLICK.

### DETECT PHISHING. PROTECT INFORMATION.

**LEARN • BUILD • INNOVATE • SECURE**

⭐ If you find this project useful, consider starring the repository!

</div>
