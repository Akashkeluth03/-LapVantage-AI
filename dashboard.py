import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="PredictAI Dashboard", layout="wide")

st.title("💻 PredictAI - Laptop Price Analytics Dashboard")
st.markdown("Interact with the data insights and predict prices on the fly using our pre-trained machine learning model.")

# Load models and data
@st.cache_resource
def load_assets():
    df = pd.read_csv('dataset/laptop_data.csv')
    with open('model/model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('model/scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('model/encoders.pkl', 'rb') as f:
        encoders = pickle.load(f)
    return df, model, scaler, encoders

try:
    df, model, scaler, encoders = load_assets()
except Exception as e:
    st.error("Error loading model or data. Please ensure train_model.py has been run and generated files exist in 'model/' and 'dataset/' directories.")
    st.stop()

# Sidebar for interactive prediction
st.sidebar.header("🔧 Predict Laptop Price")

brand = st.sidebar.selectbox("Brand", sorted(df['Brand'].unique()))
processor = st.sidebar.selectbox("Processor", sorted(df['Processor'].unique()))
gpu = st.sidebar.selectbox("GPU", sorted(df['GPU'].unique()))
os_name = st.sidebar.selectbox("OS", sorted(df['OS'].unique()))
ram = st.sidebar.selectbox("RAM (GB)", sorted(df['RAM_GB'].unique()))
ssd = st.sidebar.selectbox("SSD (GB)", sorted(df['SSD_GB'].unique()))
hdd = st.sidebar.selectbox("HDD (GB)", sorted(df['HDD_GB'].unique()))
screen = st.sidebar.selectbox("Screen Size (inch)", sorted(df['Screen_Size_inch'].unique()))
weight = st.sidebar.slider("Weight (kg)", 1.0, 4.0, 2.0, 0.1)

if st.sidebar.button("Predict Price"):
    input_dict = {
        'Brand': brand, 'RAM_GB': ram, 'SSD_GB': ssd, 'HDD_GB': hdd,
        'Processor': processor, 'GPU': gpu, 'OS': os_name,
        'Screen_Size_inch': screen, 'Weight_kg': weight
    }
    input_df = pd.DataFrame([input_dict])
    
    # Categorical transformation
    for col in ['Brand', 'Processor', 'GPU', 'OS']:
        input_df[col] = encoders[col].transform(input_df[col])
        
    # Scale
    numerical_cols = ['RAM_GB', 'SSD_GB', 'HDD_GB', 'Screen_Size_inch', 'Weight_kg']
    input_df[numerical_cols] = scaler.transform(input_df[numerical_cols])
    
    prediction = model.predict(input_df)[0]
    st.sidebar.success(f"Estimated Price: ₹ {prediction:,.2f}")

# Main dashboard charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Price Distribution")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(df['Price_INR'], kde=True, ax=ax, color='purple')
    ax.set_title("Distribution of Laptop Prices (INR)")
    st.pyplot(fig)

with col2:
    st.subheader("🏷️ Brand vs Price Boxplot")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(x='Brand', y='Price_INR', data=df, ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

col3, col4 = st.columns(2)

with col3:
    st.subheader("⚡ RAM vs Price")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x='RAM_GB', y='Price_INR', data=df, ax=ax)
    st.pyplot(fig)

with col4:
    st.subheader("💾 SSD vs Price")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x='SSD_GB', y='Price_INR', data=df, ax=ax)
    st.pyplot(fig)
