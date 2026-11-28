# 💳 Credit Scoring Prediction App

A Machine Learning-based Credit Scoring Application that predicts customer credit risk using personal, financial, and loan-related information.

The application uses a trained Machine Learning model and an interactive Streamlit interface to classify customers into **Low Credit Risk** and **High Credit Risk** categories.

---

## 📌 Project Overview

Credit risk assessment plays an important role in financial institutions when evaluating loan applications.

This project aims to build a Machine Learning-based system that analyzes customer information, including income, employment history, loan details, credit history, and previous defaults, to predict credit risk.

The application provides a simple interface where users can enter customer details and receive an instant prediction.

---

## ✨ Key Features

- Interactive Streamlit Web Application
- Customer Financial Information Input
- Loan Information Analysis
- Credit History Assessment
- Categorical Feature Encoding
- Machine Learning-Based Prediction
- Low Credit Risk Classification
- High Credit Risk Classification

---

## 🧠 Machine Learning Workflow

1. **Data Collection:** Using a credit risk dataset.
2. **Data Preprocessing:** Preparing customer and loan-related information.
3. **Feature Encoding:** Converting categorical values into numerical representations.
4. **Model Training:** Training a Machine Learning classification model.
5. **Model Storage:** Saving the trained model using Joblib.
6. **Prediction:** Loading the trained model to predict customer credit risk.
7. **Deployment Interface:** Building an interactive application using Streamlit.

---

## 📊 Input Features

The application accepts 11 input features:

| Feature | Description |
|---|---|
| Person Age | Customer's age |
| Person Income | Annual income |
| Home Ownership | Customer's home ownership status |
| Employment Length | Number of years employed |
| Loan Intent | Purpose of the loan |
| Loan Grade | Assigned loan grade |
| Loan Amount | Requested loan amount |
| Interest Rate | Loan interest rate |
| Loan Percent Income | Loan amount as a proportion of income |
| Previous Default | Previous credit default status |
| Credit History Length | Length of credit history |

---

## 🎯 Prediction Output

The application provides two possible classifications:

- ✅ **Low Credit Risk Customer**
- ⚠️ **High Credit Risk Customer**

The prediction is generated using the trained Machine Learning model.

---

## ⚙️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | NumPy, Pandas |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Web Framework | Streamlit |
| Dataset | CSV |
| Development Environment | VS Code, Jupyter Notebook |

---

## 📂 Project Structure

```text
CodeAlpha_CreditScoringPrediction/
│
├── app.py
├── credit_risk_dataset.csv
├── credit_scoring_model.pkl
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/mddanish183/CodeAlpha_CreditScoringPrediction.git
```

### 2. Navigate to the Project Directory

```bash
cd CodeAlpha_CreditScoringPrediction
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 📁 Dataset Information

The project includes a credit risk dataset in CSV format.

The dataset is used for developing and training the Machine Learning model to analyze customer credit risk.

**Dataset File:** `credit_risk_dataset.csv`

---

## 🎯 Project Objectives

- Understand credit risk prediction using Machine Learning.
- Analyze customer financial and loan-related information.
- Apply categorical feature encoding.
- Develop a classification-based prediction system.
- Build an interactive application for credit risk assessment.

---

## 👨‍💻 Author

**Md Danish Ali**

B.Tech Computer Science & Engineering (AI & ML) Student

- GitHub: [mddanish183](https://github.com/mddanish183)
- LinkedIn: [Md Danish Ali](https://www.linkedin.com/in/md-danish-ali-ai-ml/)
- Portfolio: [Personal Portfolio](https://md-danish-ali-portfolio.vercel.app/)

---

⭐ If you find this project interesting, feel free to explore the repository!
