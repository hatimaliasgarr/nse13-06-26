import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns      

# Load the dataset
data = pd.read_excel('NSE13-06-26.xlsx')  

# Strip whitespace from column names
data.columns = data.columns.str.strip()

# Replace null values with 0 in column 30 DAYS %CHNG
data['30 DAYS %CHNG'] = data['30 DAYS %CHNG'].fillna(0)

# Display the first few rows of the dataset
print(data.head())

# Check for missing values
print(data.isnull().sum())  

# Find for the duplicate values
print(data.duplicated().sum())  

# Check for duplicate stock names
print("\nDuplicate stock names:")
duplicate_stocks = data.duplicated(subset=['SYMBOL'], keep=False)
print(data[duplicate_stocks].sort_values('SYMBOL'))

print("\nCount of duplicate stock names:")
print(data[data.duplicated(subset=['SYMBOL'], keep=False)]['SYMBOL'].value_counts())

# Remove duplicate stock names, keeping the first occurrence
data = data.drop_duplicates(subset=['SYMBOL'], keep='first')    
# Check the shape of the dataset after removing duplicates
print("\nShape of the dataset after removing duplicates:", data.shape)
 

# Change the data type of '30 DAYS %CHNG' to numeric
data['30 DAYS %CHNG'] = pd.to_numeric(data['30 DAYS %CHNG'], errors='coerce')   

# Change the data type of '365 DAYS %CHNG' to numeric
data['365 DAYS %CHNG'] = pd.to_numeric(data['365 DAYS %CHNG'], errors='coerce')     

# save the cleaned dataset to the same Excel file
data.to_excel('NSE13-06-26.xlsx', index=False)  

