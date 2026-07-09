# 🛡️ Intelligent Cyber Security URL Phishing Detector

A Machine Learning-based web application that detects phishing websites by analyzing the structural characteristics of URLs in real time. Instead of relying on traditional blacklist databases, the system extracts meaningful textual features from URLs and predicts whether they are **Legitimate** or **Phishing** using a trained **Random Forest Classifier**.

---

## 📌 Project Overview

Phishing attacks are among the most common cybersecurity threats, often tricking users into revealing sensitive information through fake websites.

This project provides a lightweight and efficient phishing detection system that performs **real-time URL analysis** using Machine Learning. The application extracts multiple lexical features directly from a URL, transforms them into numerical data, and feeds them into a trained Random Forest model to classify the URL.

The entire system is deployed as a **Flask web application**, allowing users to scan URLs through a simple browser interface.

---

## 🚀 Features

- 🔍 Real-time phishing URL detection
- 🤖 Machine Learning powered prediction
- 🌐 No dependency on blacklist databases
- 🔒 Detects suspicious URL patterns
- 📊 Confidence score for predictions
- 🎨 Clean and responsive Flask interface
- ⚡ Fast prediction using serialized ML model

---

# 🏗 Project Architecture

```
                    User URL
                        │
                        ▼
            Feature Extraction Engine
                        │
                        ▼
      8 Numerical URL Security Features
                        │
                        ▼
          Random Forest Classifier
                        │
        ┌───────────────┴───────────────┐
        ▼                               ▼
 Legitimate URL                 Phishing URL
        │                               │
        └───────────────┬───────────────┘
                        ▼
              Flask Web Application
```

---

# 📂 Repository Structure

```text
phishing-detector/
│
├── data/
│   └── phishing_urls.csv
│
├── models/
│   └── phishing_model.pkl
│
├── src/
│   ├── feature_extraction.py
│   ├── train_model.py
│   └── eda_notebook.ipynb
│
├── templates/
│   ├── index.html
│   └── result.html
│
│
├── app.py
├── requirements.txt
└── README.md
```

---

# 🧠 Machine Learning Pipeline

### Step 1: Dataset

The model is trained using a phishing URL dataset containing over **450,000 URLs**.

Dataset includes:

- Legitimate URLs
- Phishing URLs

---

### Step 2: Feature Extraction

Each URL is converted into an **8-dimensional feature vector**.

The extracted features include:

| Feature | Description |
|----------|-------------|
| URL Length | Total number of characters |
| Number of Dots | Counts "." in URL |
| Number of Hyphens | Detects suspicious hyphen usage |
| Number of Slashes | Measures directory depth |
| HTTPS Usage | Checks secure protocol |
| Presence of IP Address | Detects raw IP usage |
| Suspicious Keywords | login, verify, secure, account, update, etc. |
| Special Characters | Counts '@', '=', '?', '&', '%', etc. |

These features are used as inputs for the Random Forest classifier.

---

### Step 3: Model Training

Algorithm Used:

- Random Forest Classifier

Why Random Forest?

- High Accuracy
- Robust against overfitting
- Handles nonlinear relationships
- Works well on tabular feature data

---

### Step 4: Prediction

When a user enters a URL:

1. URL is parsed.
2. Features are extracted.
3. Model predicts:
   - Legitimate
   - Phishing
4. Prediction confidence is displayed.

---

# 🖥 Technologies Used

## Programming

- Python 3.x

## Machine Learning

- Scikit-Learn
- Pandas
- NumPy

## Visualization

- Matplotlib
- Seaborn

## Backend

- Flask

## Frontend

- HTML
- CSS
- Jinja2

---

# 📊 Exploratory Data Analysis

EDA performed includes:

- URL Length Distribution
- Class Balance
- Feature Correlation
- Missing Value Analysis
- Feature Importance

Notebook:

```
src/eda_notebook.ipynb
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/phishing-detector.git

cd phishing-detector
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Application

Start Flask server

```bash
python app.py
```

Open browser

```
http://127.0.0.1:5000
```

---



# 📈 Model Performance

Example Metrics
Metric	Score
Accuracy  :	97.55%
Precision :	97.42%
Recall	        97.63%
F1 Score	97.52%



---

# 🧪 Example URLs

### Legitimate

```
https://www.google.com
```

```
https://github.com
```

```
https://www.microsoft.com
```

### Phishing

```
http://verify-paypal-login-security.com
```

```
http://account-update-login.xyz
```

```
http://secure-bank-login.freehost.com
```

---

# 🔍 Project Workflow

```
User Input URL
        │
        ▼
Feature Extraction
        │
        ▼
Feature Vector
        │
        ▼
Random Forest Model
        │
        ▼
Prediction
        │
        ▼
Result Page
```

---

# 📌 Future Improvements

- Deep Learning based URL detection
- Domain reputation lookup
- WHOIS information integration
- DNS feature extraction
- SSL Certificate analysis
- Browser extension deployment
- REST API support
- URL history dashboard
- Real-time threat intelligence integration

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---



## 👨‍💻 Author

**Shaik Suleman**

🎓 B.Tech – Artificial Intelligence & Machine Learning (AIML)

💻 Skills:
- Machine Learning
- Data Analytics
- Python Development
- Flask
- SQL
- Microsoft Excel
- Power BI

🔗 GitHub: https://github.com/sulemanbhai21



## ⭐ If you found this project useful, don't forget to give it a Star!