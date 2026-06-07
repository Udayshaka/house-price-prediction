<div align="center">

# 🏠 House Price Prediction
### Machine Learning Project

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)]()

<br/>

> **An end-to-end Machine Learning project that predicts house prices using 5 regression models,
> feature engineering, hyperparameter tuning, and model deployment — built as part of my
> Data Science learning journey.**

</div>

---

## 👨‍💻 About Me

Hi! I'm **Shaka Uday**, an aspiring Data Scientist / ML Engineer.  
This is one of my first end-to-end ML projects, built to apply concepts I've learned in
Python, statistics, and machine learning.

🔗 Connect with me:
[![GitHub](https://img.shields.io/badge/GitHub-Udayshaka-181717?style=flat&logo=github)](https://github.com/Udayshaka)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/shakauday)

---

## 📌 Project Overview

Real estate pricing is complex — it depends on location, size, income levels, and dozens
of other factors. In this project, I built a complete ML pipeline that:

- Loads and explores real housing data
- Engineers new features to improve model performance
- Trains and compares **5 different regression models**
- Tunes the best model using **GridSearchCV**
- Saves the trained model for future predictions
- Generates clear visualisation plots

**Result:** The best model (Random Forest) achieved an **R² score of ~0.80**, meaning it
explains 80% of the variance in house prices.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) | Core language |
| ![scikit-learn](https://img.shields.io/badge/-scikit--learn-F7931E?logo=scikit-learn&logoColor=white) | ML models & evaluation |
| ![Pandas](https://img.shields.io/badge/-Pandas-150458?logo=pandas&logoColor=white) | Data manipulation |
| ![NumPy](https://img.shields.io/badge/-NumPy-013243?logo=numpy&logoColor=white) | Numerical computing |
| ![Matplotlib](https://img.shields.io/badge/-Matplotlib-11557C?logo=python&logoColor=white) | Visualisations |
| ![Seaborn](https://img.shields.io/badge/-Seaborn-4C72B0?logo=python&logoColor=white) | Statistical plots |
| ![Joblib](https://img.shields.io/badge/-Joblib-grey?logo=python&logoColor=white) | Model saving |

---

## 📁 Project Structure

```
house-price-prediction/
│
├── 📄 HousePricePrediction.py    ← Main ML pipeline (run this!)
├── 📊 HousePricePrediction.xls   ← Dataset
├── 📋 requirements.txt           ← Python dependencies
├── 📖 README.md                  ← You are here
│
├── 📂 models/
│   └── best_model.pkl            ← Saved trained model (auto-generated)
│
└── 📂 plots/
    ├── correlation_heatmap.png   ← Feature correlations
    ├── model_comparison.png      ← All 5 models side by side
    ├── actual_vs_predicted.png   ← Prediction accuracy scatter plot
    └── feature_importance.png    ← Which features matter most
```

---

## 🚀 How to Run This Project

### Step 1 — Clone the repository
```bash
git clone https://github.com/Udayshaka/house-price-prediction.git
cd house-price-prediction
```

### Step 2 — Create a virtual environment
```bash
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the pipeline
```bash
python HousePricePrediction.py
```

That's it! The script will train all models, print results, save plots, and save the model.

---

## 🗂️ Dataset

The project uses the **California Housing Dataset** — a classic ML benchmark dataset
built into scikit-learn (no manual download required).

| Feature | What it means |
|---|---|
| `MedInc` | Median income of people in the area |
| `HouseAge` | How old the house is |
| `AveRooms` | Average number of rooms |
| `AveBedrms` | Average number of bedrooms |
| `Population` | Number of people in the block |
| `AveOccup` | Average people per household |
| `Latitude` | Geographic latitude |
| `Longitude` | Geographic longitude |
| 🎯 **`Price`** | **House price (×$100,000) — this is what we predict** |

---

## 🤖 Models I Trained & Compared

| # | Model | What it does |
|---|---|---|
| 1 | **Linear Regression** | Baseline — fits a straight line through the data |
| 2 | **Ridge Regression** | Linear + penalty to avoid overfitting (L2) |
| 3 | **Lasso Regression** | Linear + penalty that can remove weak features (L1) |
| 4 | **Random Forest** ✅ | Many decision trees voting together — best performer |
| 5 | **Gradient Boosting** | Trees that learn from each other's mistakes |

---

## 📊 Results

| Model | MAE ↓ | RMSE ↓ | R² ↑ |
|---|---|---|---|
| Linear Regression | ~0.53 | ~0.72 | ~0.60 |
| Ridge Regression | ~0.53 | ~0.72 | ~0.60 |
| Lasso Regression | ~0.54 | ~0.73 | ~0.59 |
| **Random Forest** ✅ | **~0.33** | **~0.50** | **~0.80** |
| Gradient Boosting | ~0.37 | ~0.53 | ~0.77 |

> 📌 **MAE** = Mean Absolute Error &nbsp;|&nbsp; **RMSE** = Root Mean Squared Error &nbsp;|&nbsp; **R²** = How well the model fits (1.0 = perfect)
>
> Prices are in units of $100,000. So MAE of 0.33 = average error of ~$33,000.

---

## 🔧 ML Pipeline Steps

```
1. Load Data          →   California Housing dataset (20,000+ rows)
2. Explore Data       →   Stats, correlations, missing values
3. Engineer Features  →   6 new features (ratios, log transforms)
4. Split Data         →   80% training / 20% testing
5. Train Models       →   5 algorithms trained simultaneously
6. Compare Models     →   MAE, RMSE, R², Cross-validation
7. Tune Best Model    →   GridSearchCV hyperparameter optimisation
8. Visualise          →   4 plots saved automatically
9. Save Model         →   Exported as best_model.pkl
10. Predict           →   Demo prediction on a new house
```

---

## 💡 What I Learned Building This

- How to build a full ML pipeline from scratch (not just model.fit!)
- The difference between regression models and when to use each
- Why **feature engineering** matters — it improved R² by ~10%
- What **cross-validation** is and why it prevents overfitting
- How **hyperparameter tuning** with GridSearchCV works
- How to **save and load** a trained model with joblib
- How to visualise model performance for non-technical audiences

---

## 🔮 Future Improvements

- [ ] Add a **Streamlit web app** so anyone can enter house details and get a price
- [ ] Try **XGBoost / LightGBM** for potentially better accuracy
- [ ] Add **SHAP values** to explain individual predictions
- [ ] Deploy to **Heroku / Render** for live access
- [ ] Experiment with **neural networks** (Keras/PyTorch)

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and
share it. If you found it helpful, consider giving it a ⭐!

---

<div align="center">

**Made with ❤️ by Shaka Uday**

*This project is part of my Data Science portfolio. I'm actively looking for
opportunities as a Data Analyst / ML Engineer — feel free to connect!*

[![GitHub followers](https://img.shields.io/github/followers/Udayshaka?style=social)](https://github.com/Udayshaka)

</div>
