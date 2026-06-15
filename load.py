import pandas as pd
from sqlalchemy import create_engine

# PostgreSQL connection string
# Update these credentials with your PostgreSQL details
db_user = 'postgres'          
db_password = 'root'      
db_host = 'localhost'         
db_port = '5432'              
db_name = 'NSE13-06-26'          

# Create connection string
connection_string = f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'

# Create SQLAlchemy engine
engine = create_engine(connection_string)

# Load the NSE data from Excel file
print("Loading data from Excel file...")
data = pd.read_excel('NSE13-06-26.xlsx')

# Strip whitespace from column names
data.columns = data.columns.str.strip()

# Load data to PostgreSQL table
print("Loading data to PostgreSQL database...")
data.to_sql('nse_stocks', con=engine, if_exists='replace', index=False)

print("Data successfully loaded to PostgreSQL!")
print(f"Total rows loaded: {len(data)}")
