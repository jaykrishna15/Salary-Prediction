# 💼 Employee Salary Prediction using Machine Learning

## 📌 Project Overview

This project focuses on predicting employee salaries using Machine Learning techniques based on multiple professional and organizational factors such as:

* Job Title
* Experience Level
* Education Level
* Industry
* Company Size
* Location
* Remote Work
* Skill Count
* Certifications

The project includes:

* Complete Exploratory Data Analysis (EDA)
* Data Preprocessing Pipeline
* Multiple Machine Learning Regression Models
* Model Evaluation and Comparison
* Streamlit Web Application for Salary Prediction

---

# 🎯 Business Objective

Organizations often struggle to estimate competitive salary ranges for employees across different industries and experience levels.

This project helps:

* HR teams estimate fair salaries
* Companies analyze salary trends
* Job seekers understand expected salary ranges
* Recruiters improve compensation strategies

The model predicts salary based on employee-related attributes using regression algorithms.

---

# 📂 Dataset Information

The dataset contains:

* **250,000 records**
* **12 technology job roles**
* Salary ranges from **$32K to $333K**
* Multiple countries and industries
* Different education levels and company sizes

### Features Used

| Feature          | Description               |
| ---------------- | ------------------------- |
| job_title        | Employee Job Role         |
| experience_years | Total years of experience |
| education_level  | Highest qualification     |
| industry         | Industry sector           |
| company_size     | Size of the company       |
| location         | Employee location         |
| remote_work      | Remote or onsite work     |
| skill_count      | Number of skills          |
| certifications   | Number of certifications  |
| salary           | Target variable           |

---

# 🛠️ Technologies Used

## Programming Language

* Python

## Libraries

* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn
* XGBoost
* Streamlit

---

# 📊 Exploratory Data Analysis (EDA)

The project includes detailed EDA to understand:

* Data distribution
* Missing values
* Duplicate records
* Salary trends
* Relationship between experience and salary
* Industry-wise salary comparison
* Education impact on salary
* Remote work impact on salary

### Key Insights

* Employees with higher experience generally earn higher salaries.
* Education level significantly affects salary.
* Skill count and certifications positively influence salary.
* Company size impacts compensation.
* Remote work opportunities vary across industries.

---

# ⚙️ Data Preprocessing

The preprocessing pipeline was built using Scikit-learn pipelines.

## Numerical Features

* Standard Scaling

## Ordinal Encoding

Applied to:

* Education Level
* Company Size

## One-Hot Encoding

Applied to:

* Job Title
* Industry
* Location
* Remote Work

## Train-Test Split

* Training Data: 80%
* Testing Data: 20%

---

# 🤖 Machine Learning Models Used

The following regression algorithms were implemented and compared:

| Model                       | Purpose                            |
| --------------------------- | ---------------------------------- |
| Linear Regression           | Baseline model                     |
| Ridge Regression            | Regularized linear model           |
| Lasso Regression            | Feature selection + regularization |
| K-Nearest Neighbors         | Distance-based prediction          |
| Decision Tree Regressor     | Tree-based model                   |
| Random Forest Regressor     | Ensemble learning                  |
| Bagging Regressor           | Bootstrap aggregation              |
| Gradient Boosting Regressor | Boosting technique                 |
| AdaBoost Regressor          | Adaptive boosting                  |
| XGBoost Regressor           | Advanced boosting algorithm        |

---

# 📈 Model Evaluation

Models were evaluated using regression metrics such as:

* R² Score
* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)

The best-performing model was selected based on prediction accuracy.

---

# 🖥️ Streamlit Web Application

A Streamlit application was developed to make the model interactive and user-friendly.

## Features of the App

* User-friendly interface
* Real-time salary prediction
* Input employee details dynamically
* Fast prediction generation
* Interactive UI for recruiters and job seekers

## User Inputs in Streamlit

Users can enter:

* Job Title
* Experience Years
* Education Level
* Industry
* Company Size
* Location
* Remote Work Type
* Skill Count
* Certifications

The application predicts the estimated salary instantly.

---

# 🚀 How to Run the Project

## Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

## Step 2: Navigate to the Project Folder

```bash
cd your-repository-name
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```bash
├── DataSet.csv
├── ML_Project-2.ipynb
├── app.py
├── model.pkl
├── requirements.txt
└── README.md
```

---

# 📷 Suggested Screenshots

You can add:

* Streamlit Home Page
* Salary Prediction Page
* EDA Visualizations
* Model Comparison Graphs

---

# 🔥 Future Improvements

Possible future enhancements:

* Deploy using Streamlit Cloud or Render
* Add Deep Learning models
* Integrate salary trend dashboards
* Add real-time API integration
* Improve UI/UX design
* Add authentication system

---

# 🌐 Deployment Options

You can deploy this project using:

* Streamlit Community Cloud
* Render
* Railway
* Hugging Face Spaces
* Azure Web Apps

---

# 📚 Learning Outcomes

Through this project, the following concepts were implemented:

* End-to-End Machine Learning Pipeline
* Data Cleaning and EDA
* Feature Engineering
* Encoding Techniques
* Model Building and Evaluation
* Pipeline Automation
* Streamlit Deployment

---

# 👨‍💻 Author

## Golla Jaya Krishna

### Skills

* Python
* SQL
* Power BI
* Machine Learning
* Deep Learning(ANN, RNN, CNN)
* Gen AI
* Data Analysis
* Streamlit

### LinkedIn

urlLinkedIn Profile[https://linkedin.com/in/jaya-krishna-golla](https://linkedin.com/in/jaya-krishna-golla)

### GitHub

urlGitHub Profile[https://github.com/jaykrishna15](https://github.com/jaykrishna15)

---

# ⭐ Conclusion

This project demonstrates a complete Machine Learning workflow from data preprocessing to deployment using Streamlit. It showcases practical implementation of regression models for solving real-world salary prediction problems and highlights skills in Data Science, Machine Learning, and Web Application Development.

