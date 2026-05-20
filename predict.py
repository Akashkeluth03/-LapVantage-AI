import sys
import pandas as pd
import numpy as np
import pickle
import argparse

def main():
    parser = argparse.ArgumentParser(description="Predict laptop price from command line.")
    parser.add_argument('--brand', type=str, required=True, help="Brand of the laptop")
    parser.add_argument('--ram', type=int, required=True, help="RAM in GB")
    parser.add_argument('--ssd', type=int, required=True, help="SSD capacity in GB")
    parser.add_argument('--hdd', type=int, required=True, help="HDD capacity in GB")
    parser.add_argument('--processor', type=str, required=True, help="Processor name")
    parser.add_argument('--gpu', type=str, required=True, help="GPU name")
    parser.add_argument('--os', type=str, required=True, help="Operating System")
    parser.add_argument('--screen', type=float, required=True, help="Screen size in inches")
    parser.add_argument('--weight', type=float, required=True, help="Weight in kg")
    
    args = parser.parse_args()
    
    # Load Models
    try:
        with open('model/model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('model/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('model/encoders.pkl', 'rb') as f:
            encoders = pickle.load(f)
    except FileNotFoundError:
        print("Models not found. Please run train_model.py first.")
        sys.exit(1)
        
    input_dict = {
        'Brand': args.brand,
        'RAM_GB': args.ram,
        'SSD_GB': args.ssd,
        'HDD_GB': args.hdd,
        'Processor': args.processor,
        'GPU': args.gpu,
        'OS': args.os,
        'Screen_Size_inch': args.screen,
        'Weight_kg': args.weight
    }
    
    input_df = pd.DataFrame([input_dict])
    
    # Categorical transformation
    for col in ['Brand', 'Processor', 'GPU', 'OS']:
        if input_df[col][0] not in encoders[col].classes_:
            input_df[col] = encoders[col].transform([encoders[col].classes_[0]])
        else:
            input_df[col] = encoders[col].transform(input_df[col])
            
    # Scale
    numerical_cols = ['RAM_GB', 'SSD_GB', 'HDD_GB', 'Screen_Size_inch', 'Weight_kg']
    input_df[numerical_cols] = scaler.transform(input_df[numerical_cols])
    
    prediction = model.predict(input_df)[0]
    print(f"\n--- Prediction Result ---")
    print(f"Predicted Laptop Price: ₹ {prediction:,.2f}")

if __name__ == '__main__':
    main()
