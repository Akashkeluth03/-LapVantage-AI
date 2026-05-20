# AI-Based Laptop Price Prediction System

![Project Banner](static/images/brand_vs_price.png)

## 📌 Project Abstract
The **AI-Based Laptop Price Prediction System** is a full-stack Machine Learning application designed to estimate laptop prices accurately based on user-selected hardware configurations. As the electronics market grows increasingly complex, predicting the fair value of a laptop requires understanding non-linear relationships among numerous specifications (RAM, GPU, CPU, Storage, etc.). This project solves that problem by implementing advanced regression algorithms behind a futuristic, user-friendly web interface.

## ⚠️ Problem Statement
Consumers and retailers often find it difficult to estimate the fair price of a laptop due to rapidly changing technologies, fluctuating market trends, and a vast array of configuration options. This creates a need for an automated, data-driven system capable of evaluating a laptop's hardware specifications and instantly outputting a reliable market price estimate.

## 🏗️ System Architecture
1. **Data Collection & Preprocessing**: Synthetic real-world-like data generation, handling missing values, encoding categorical variables (Brand, CPU, GPU), and feature scaling using StandardScaler.
2. **Model Training Pipeline**: Splitting data into train/test sets, and applying algorithms.
3. **Machine Learning Core**: Random Forest Regressor acts as the primary predictive engine.
4. **Backend (Flask)**: Exposes routes for the UI, loads pickle files dynamically, and handles real-time predictions.
5. **Frontend (UI/UX)**: A responsive, glassmorphism-themed interface built using HTML, CSS (Tailwind), and JS, ensuring a premium user experience.

## 🔬 Methodology & Machine Learning Pipeline
`Dataset -> Data Cleaning -> Feature Engineering -> Label Encoding -> StandardScaler -> Train/Test Split -> Random Forest Regressor -> Prediction -> Save Model (.pkl)`

## 🤖 Algorithms Used
1. **Random Forest Regressor (Main Model)**: Selected for its high accuracy, robustness to outliers, and ability to capture complex, non-linear relationships between hardware components and price.
2. **Linear Regression (Comparison)**: Used as a baseline model to highlight the necessity of complex ensemble methods for this specific problem domain.

## ✨ Advantages
- **High Accuracy**: Utilizes advanced ensemble learning for precise estimations.
- **Real-Time Prediction**: Delivers immediate price predictions directly through a web browser.
- **Premium UX**: Modern, responsive, dark-mode ready interface.
- **Data Persistence**: Uses SQLite to maintain a history of predictions.
- **Modular Codebase**: Clean architecture making it easy to integrate additional features later.

## 🚀 Future Scope
- Integration of a web scraper for real-time market price updates.
- Expansion to include mobile phones and desktop PCs.
- Full transition of the embedded chatbot to an LLM-based RAG architecture.
- Implementation of an Admin panel for model retraining via UI.

## 🏁 Conclusion
This project successfully demonstrates the integration of Machine Learning within a modern web development framework. By bridging data science with full-stack development, it delivers a practical, highly polished product capable of solving real-world pricing ambiguities.

---

## 🛠️ Installation Steps (Local Run)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Laptop-Price-Prediction.git
   cd Laptop-Price-Prediction
   ```

2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate Dataset & Train Model:**
   ```bash
   python dataset/laptop_data_generator.py
   python train_model.py
   ```

5. **Run the Flask App:**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

---

## 🌍 Deployment Instructions

### Deploying on Render / Railway / Heroku
1. Make sure you have a `requirements.txt` and `Procfile` (or configure the start command on the platform).
2. Start Command: `gunicorn app:app`
3. Connect your GitHub repository to the hosting platform.
4. Deploy the main branch. The platform will automatically install dependencies and run Gunicorn.

---

## 🎓 Viva Questions and Answers

**Q1: Why did you choose Random Forest over Linear Regression?**
A: Laptop prices do not have a strict linear relationship with their components (e.g., a high-end GPU adds exponentially more cost than a low-end one). Random Forest captures these non-linearities and interactions better than Linear Regression.

**Q2: What is Label Encoding and why was it used?**
A: Label Encoding converts categorical text data (like Brand names or CPU models) into numbers, which is necessary because machine learning models only understand numerical input.

**Q3: How did you evaluate the performance of your model?**
A: We used R² Score (variance explained by the model), Mean Absolute Error (MAE), and Root Mean Squared Error (RMSE) to quantify the difference between predicted and actual prices.

**Q4: What role does Pickle play in your project?**
A: Pickle is used to serialize and save the trained ML model, scaler, and encoders to disk. This allows the Flask app to load the pre-trained model instantly without needing to retrain it on every server start.
