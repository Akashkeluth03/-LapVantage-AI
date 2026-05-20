import pandas as pd
import numpy as np
import random
import os

def generate_laptop_data(num_records=1000):
    np.random.seed(42)
    random.seed(42)

    brands = ['Apple', 'HP', 'Acer', 'Asus', 'Dell', 'Lenovo', 'MSI', 'Razer']
    rams = [4, 8, 16, 32, 64]
    ssds = [0, 128, 256, 512, 1024, 2048]
    hdds = [0, 500, 1000, 2000]
    processors = [
        'Intel Core i3', 'Intel Core i5', 'Intel Core i7', 'Intel Core i9',
        'AMD Ryzen 3', 'AMD Ryzen 5', 'AMD Ryzen 7', 'AMD Ryzen 9',
        'Apple M1', 'Apple M2'
    ]
    gpus = [
        'Intel Iris Xe', 'Intel UHD Graphics', 
        'NVIDIA GTX 1650', 'NVIDIA RTX 3050', 'NVIDIA RTX 3060', 
        'NVIDIA RTX 4060', 'NVIDIA RTX 4080', 
        'AMD Radeon RX 6500M', 'AMD Radeon Graphics',
        'Apple GPU'
    ]
    oses = ['Windows 10', 'Windows 11', 'macOS', 'Linux', 'No OS']
    screen_sizes = [13.3, 14.0, 15.6, 16.0, 17.3]
    
    data = []
    
    for _ in range(num_records):
        brand = random.choice(brands)
        
        # Apple constraint logic
        if brand == 'Apple':
            os_name = 'macOS'
            processor = random.choice(['Apple M1', 'Apple M2', 'Intel Core i5', 'Intel Core i7', 'Intel Core i9'])
            gpu = 'Apple GPU' if 'Apple' in processor else random.choice(['Intel Iris Xe', 'AMD Radeon Pro'])
            hdd = 0
            screen = random.choice([13.3, 14.0, 16.0])
            ram = random.choice([8, 16, 32, 64])
        else:
            os_name = random.choice(['Windows 10', 'Windows 11', 'Linux', 'No OS'])
            processor = random.choice([p for p in processors if 'Apple' not in p])
            gpu = random.choice([g for g in gpus if 'Apple' not in g])
            hdd = random.choice(hdds)
            screen = random.choice([14.0, 15.6, 16.0, 17.3])
            ram = random.choice(rams)
            
        ssd = random.choice(ssds)
        if ssd == 0 and hdd == 0:
            ssd = 256  # Make sure every laptop has storage
            
        weight = round(random.uniform(1.1, 3.2), 2)
        if screen == 17.3:
            weight += 0.5
        elif screen == 13.3:
            weight -= 0.2
            
        # Price Calculation Logic (Base in INR)
        price = 20000
        
        # Brand Premium
        if brand == 'Apple': price += 40000
        elif brand == 'Razer': price += 50000
        elif brand == 'MSI': price += 15000
        elif brand == 'Dell': price += 10000
        
        # RAM Premium
        price += (ram * 1200)
        
        # SSD Premium
        price += (ssd * 30)
        
        # HDD Premium
        price += (hdd * 5)
        
        # Processor Premium
        if 'i9' in processor or 'Ryzen 9' in processor: price += 35000
        elif 'i7' in processor or 'Ryzen 7' in processor: price += 20000
        elif 'i5' in processor or 'Ryzen 5' in processor: price += 10000
        elif 'M2' in processor: price += 25000
        elif 'M1' in processor: price += 15000
            
        # GPU Premium
        if 'RTX 4080' in gpu: price += 70000
        elif 'RTX 4060' in gpu: price += 40000
        elif 'RTX 3060' in gpu: price += 25000
        elif 'RTX 3050' in gpu: price += 15000
        elif 'GTX 1650' in gpu: price += 8000
        elif 'Apple GPU' in gpu: price += 10000
            
        # OS Premium
        if os_name in ['Windows 11', 'Windows 10']: price += 3000
        elif os_name == 'macOS': price += 5000
            
        # Screen Premium
        price += (screen - 13.0) * 1500
        
        # Add some random noise (-10% to +10%)
        noise = random.uniform(0.9, 1.1)
        price = int(price * noise)
        
        # Round to nearest 90 or 99
        price = (price // 100) * 100 + 99
        
        data.append({
            'Brand': brand,
            'RAM_GB': ram,
            'SSD_GB': ssd,
            'HDD_GB': hdd,
            'Processor': processor,
            'GPU': gpu,
            'OS': os_name,
            'Screen_Size_inch': screen,
            'Weight_kg': round(weight, 2),
            'Price_INR': price
        })
        
    df = pd.DataFrame(data)
    
    # Save to CSV
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, 'laptop_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Generated {num_records} laptop records and saved to {output_path}")

if __name__ == '__main__':
    generate_laptop_data(1500)
