
# Student Performance Analysis Project

import pandas as pd

# Load Dataset
df = pd.read_csv("Student_analysis.csv")

# Display Project Title
print("STUDENT PERFORMANCE ANALYSIS")
print("--------------------------------")

# Display First 5 Rows
print("\nFirst 5 Records:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nDataset Columns:")
print(df.columns)

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

