import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
import joblib

# Load data
df = pd.read_csv('data/karachi_housing.csv')

# Features and target
X = df[['city', 'bedrooms', 'bathrooms', 'area']]
y = df['price']

# Preprocessing for city (categorical)
preprocessor = ColumnTransformer(transformers=[
    ('cat', OneHotEncoder(), ['city'])
], remainder='passthrough')

# Model pipeline
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# Split and train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, 'model.pkl')
print("Model trained and saved as model.pkl")
