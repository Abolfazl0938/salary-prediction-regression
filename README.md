# 💼 Salary Prediction using Simple Linear Regression

A clean, end-to-end Machine Learning project demonstrating **Simple Linear Regression** from scratch using Python, Scikit-Learn, and Pandas. This project models the relationship between an employee's years of professional experience and their annual salary.

---

## 📌 Project Overview

The objective of this project is to predict an individual's salary based on their years of experience using historical data. The dataset consists of 30 employee records with two primary attributes:
- `YearsExperience`: Total years of relevant professional experience (Independent Variable / Feature $X$).
- `Salary`: Annual salary in USD (Dependent Variable / Target $y$).

---

## 📊 Methodology & Workflow

1. **Exploratory Data Analysis (EDA):** Visualized the distribution and identified a strong positive linear relationship between experience and compensation.
2. **Data Splitting:** Divided the dataset using an 80/20 train-test split (`random_state=42`):
   - Training Set: 24 samples
   - Testing Set: 6 unseen samples
3. **Model Training:** Fitted a `LinearRegression` model using Scikit-Learn.
4. **Model Evaluation:** Evaluated predictive performance on the test set using standard regression metrics.

---

## 📐 Mathematical Formulation

The linear model learned the following optimal parameters:

$$\text{Salary} = (w \times \text{YearsExperience}) + b$$

- **Slope / Weight ($w$):** `9423.82` (On average, each additional year of experience increases annual salary by ~$9,424).
- **Intercept / Bias ($b$):** `25321.58` (The theoretical baseline salary extrapolation for zero years of experience).

$$\text{Salary} = (9423.82 \times \text{YearsExperience}) + 25321.58$$

---

## 📈 Evaluation Results (Test Set)

On the unseen test set (6 samples), the model achieved the following performance metrics:

| Metric | Value | Interpretation |
| :--- | :--- | :--- |
| **$R^2$ Score** | **0.9024 (90.24%)** | ~90.2% of the variance in salary is explained by experience |
| **MAE** | **$6,286.45** | Average absolute prediction error |
| **RMSE** | **$7,059.04** | Root mean squared error penalizing larger deviations |

---

## 🛠️ Tech Stack & Libraries

- **Language:** Python 3.10+
- **Data Manipulation:** `pandas`, `numpy`
- **Visualization:** `matplotlib`, `seaborn`
- **Machine Learning:** `scikit-learn`
- **UI (Upcoming):** `flet`

---

## 🚀 How to Run Locally

1. **Clone the repository:**
```bash
   git clone https://github.com/Abolfazl0938/salary-prediction-regression.git
   cd salary-prediction-regression
   
2.Install dependencies:
bash
   pip install pandas numpy matplotlib scikit-learn
   
3.Run the Jupyter Notebook: Open salary_analysis.ipynb in VS Code or Jupyter Lab and execute all cells.
👤 Author

Developed by Abolfazl as part of the Machine Learning & AI Engineering path.