import pandas as pd
import numpy as np

# Sample data generation
np.random.seed(42)

cities = ['Karachi', 'Lahore', 'Islamabad', 'Rawalpindi']
data = []

for _ in range(500):
    city = np.random.choice(cities)
    bedrooms = np.random.randint(1, 6)
    bathrooms = np.random.randint(1, 4)
    area = np.random.randint(300, 3000)  # in square feet
    
    # Random price generation (roughly realistic)
    # Example: price in PKR (millions)
    price = (bedrooms * 2_000_000 + bathrooms * 1_000_000 + area * 25_000) * np.random.uniform(0.9, 1.1)

    data.append([city, bedrooms, bathrooms, area, price])

df = pd.DataFrame(data, columns=['city', 'bedrooms', 'bathrooms', 'area', 'price'])
df.to_csv('karachi_housing.csv', index=False)
print("Sample data generated: karachi_housing.csv")
