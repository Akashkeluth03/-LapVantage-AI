import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle
import os

def create_dirs_if_not_exist():
    dirs = ['model', 'static/images']
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)

def train_and_save():
    print("Starting ML Pipeline...")
    create_dirs_if_not_exist()
    
    # 1. Load Dataset
    data_path = 'dataset/laptop_data.csv'
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found!")
        return
        
    df = pd.read_csv(data_path)
    print(f"Dataset shape: {df.shape}")
    
    # 2. Data Cleaning (Handling Missing Values)
    # Even though synthetic data has no nulls, we add this as per requirements
    if df.isnull().sum().sum() > 0:
        print("Handling missing values...")
        df.fillna(method='ffill', inplace=True)
        
    # Generate Visualizations BEFORE encoding
    generate_visualizations(df)
        
    # 3. Label Encoding
    categorical_cols = ['Brand', 'Processor', 'GPU', 'OS']
    numerical_cols = ['RAM_GB', 'SSD_GB', 'HDD_GB', 'Screen_Size_inch', 'Weight_kg']
    
    encoders = {}
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le
        
    # 4. Feature Scaling
    X = df.drop('Price_INR', axis=1)
    y = df['Price_INR']
    
    scaler = StandardScaler()
    X_scaled = X.copy()
    X_scaled[numerical_cols] = scaler.fit_transform(X[numerical_cols])
    
    # 5. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
    
    # 6. Train Models
    print("Training Linear Regression (Comparison)...")
    lr = LinearRegression()
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    print_metrics("Linear Regression", y_test, lr_pred)
    
    print("\nTraining Random Forest Regressor (Main Model)...")
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    print_metrics("Random Forest Regressor", y_test, rf_pred)
    
    # 7. Save Models and Processors
    print("\nSaving Models and Processors to 'model/' directory...")
    with open('model/model.pkl', 'wb') as f:
        pickle.dump(rf, f)
        
    with open('model/scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
        
    with open('model/encoders.pkl', 'wb') as f:
        pickle.dump(encoders, f)
        
    print("Pipeline Complete! All files saved successfully.")

def print_metrics(model_name, y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    
    print(f"--- {model_name} Metrics ---")
    print(f"MAE:  ₹ {mae:.2f}")
    print(f"RMSE: ₹ {rmse:.2f}")
    print(f"R² Score: {r2:.4f}")

def generate_visualizations(df):
    print("Generating Visualizations...")
    sns.set_theme(style="whitegrid")
    
    # 1. Price Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Price_INR'], kde=True, color='blue')
    plt.title('Laptop Price Distribution')
    plt.xlabel('Price in INR')
    plt.ylabel('Frequency')
    plt.savefig('static/images/price_distribution.png')
    plt.close()
    
    # 2. Brand-wise Comparison
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='Brand', y='Price_INR', data=df)
    plt.title('Brand vs Price')
    plt.xlabel('Brand')
    plt.ylabel('Price in INR')
    plt.savefig('static/images/brand_vs_price.png')
    plt.close()
    
    # 3. RAM vs Price
    plt.figure(figsize=(10, 6))
    sns.barplot(x='RAM_GB', y='Price_INR', data=df, errorbar=None)
    plt.title('RAM vs Average Price')
    plt.xlabel('RAM (GB)')
    plt.ylabel('Average Price in INR')
    plt.savefig('static/images/ram_vs_price.png')
    plt.close()
    
    # 4. SSD vs Price
    plt.figure(figsize=(10, 6))
    sns.barplot(x='SSD_GB', y='Price_INR', data=df, errorbar=None)
    plt.title('SSD vs Average Price')
    plt.xlabel('SSD (GB)')
    plt.ylabel('Average Price in INR')
    plt.savefig('static/images/ssd_vs_price.png')
    plt.close()
    
    # 5. Correlation Heatmap (only numerical before encoding)
    numeric_df = df.select_dtypes(include=[np.number])
    plt.figure(figsize=(10, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('static/images/correlation_heatmap.png')
    plt.close()

if __name__ == '__main__':
    train_and_save()
