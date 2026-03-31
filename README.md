# 📊 Customer Churn Prediction using Machine Learning

## 🚀 Project Overview

This project predicts whether a customer will churn (leave the service) or stay using Machine Learning techniques. It helps businesses identify high-risk customers and take proactive steps to improve retention and reduce losses.

---

## 🎯 Objective

* Predict customer churn (Yes/No)
* Improve customer retention
* Reduce business losses
* Enable data-driven decision making

---

## 📂 Dataset

* **IBM Telco Customer Churn Dataset**
* File: `data/IBM Telco Customer Churn.csv`
* Features include:

  * Tenure
  * Monthly Charges
  * Total Charges
  * Contract Type
  * Payment Method
  * Services (Online Security, Tech Support, etc.)

---

## 🔧 Data Preprocessing

* Checked and handled missing values
* Applied One-Hot Encoding for categorical features
* Feature scaling using **StandardScaler**
* Handled class imbalance using **SMOTE**

---

## 📊 Exploratory Data Analysis (EDA)

* Churn distribution analysis
* Contract type vs churn
* Tenure vs churn
* Monthly charges vs churn
* Payment method vs churn

---

## 🤖 Models Used

* Logistic Regression
* Decision Tree
* Random Forest
* Gradient Boosting
* AdaBoost
* KNN
* SVM
* XGBoost
* LightGBM ✅ (Final Model)

---

## ⚙️ Model Optimization

* Hyperparameter tuning
* SMOTE for handling imbalance
* Threshold tuning for balanced performance

---

## 🏆 Final Model

**LightGBM with SMOTE and Threshold Tuning (Balanced Performance)**

### 📈 Performance:

* Accuracy: **78%**
* Recall: **69%**
* F1 Score: **62%**

✔ Balanced performance between precision and recall
✔ Improved detection of churn customers

---

## 📊 Key Insights

* Low tenure customers → High churn risk
* Month-to-month contracts → Highest churn
* High monthly charges → Higher churn probability
* Tech Support & Online Security reduce churn

---

## 📦 Model Files

Stored in `src/`:

* model.pkl
* scaler.pkl
* columns.pkl
* threshold.pkl

Ensures consistency between training and deployment by preserving feature structure and scaling.

---

## 🚀 Deployment

* Built using **Streamlit**
* Users input customer details
* Model predicts:

  * Churn Probability
  * Risk Level (Stay / Churn)

---

## 📸 Project Screenshots

### 📊 Churn Distribution

![Churn](outputs/churn_distribution.png)

### 📈 Contract vs Churn

![Contract](outputs/churn_by_contract.png)

### 📉 Tenure vs Churn

![Tenure](outputs/churn_vs_tenure.png)

### 💳 Payment Method vs Churn

![Payment](outputs/churn_vs_payment_method.png)

### 📊 Monthly Charges vs Churn

![Charges](outputs/monthly_charges_vs_churn.png)

### 🤖 Model Comparison

![Model Comparison](outputs/model_comparison_confusion_matrix.png)

### 🎯 Final Model Result

![Final Model](outputs/final_model_confusion_matrix.png)

### 🔍 SHAP Summary (Model Explainability)

![SHAP](outputs/shap_summary_plot.png)

---

## ▶️ How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
```

2. Navigate to project folder:

```bash
cd <your-repo-name>
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run src/app.py
```

---

## 📁 Project Structure

```
Customer-Churn-Prediction/
│
├── data/
│   └── IBM Telco Customer Churn.csv
│
├── notebook/
│   └── Customer_Churn_Prediction_using_ML.ipynb
│
├── presentation/
│   └── Customer_Churn_Prediction.pptx
│
├── outputs/
│   ├── churn_distribution.png
│   ├── churn_by_contract.png
│   ├── churn_vs_payment_method.png
│   ├── churn_vs_tenure.png
│   ├── monthly_charges_vs_churn.png
│   ├── model_comparison_confusion_matrix.png
│   ├── final_model_confusion_matrix.png
│   ├── lightgbm_feature_importance.png
│   ├── shap_summary_plot.png
│   └── shap_feature_importance.png
│
├── src/
│   ├── app.py
│   ├── model.pkl
│   ├── scaler.pkl
│   ├── columns.pkl
│   ├── threshold.pkl
│
├── README.md
├── requirements.txt
```

---

## 📦 Technologies Used

* Python
* Pandas, NumPy
* Scikit-learn
* LightGBM
* XGBoost
* Matplotlib, Seaborn
* SHAP
* Streamlit

---

## 📌 Future Scope

* Add real-time data integration
* Improve model using deep learning
* Deploy as REST API
* Build mobile/web application

---

## 💡 Conclusion

This project delivers a scalable and business-ready solution for predicting customer churn. By combining SMOTE and threshold tuning, the model achieves balanced performance and effectively identifies high-risk customers, making it highly valuable for real-world decision-making.

---

## 👨‍💻 Author

**Vishal Singh Rajpurohit**
