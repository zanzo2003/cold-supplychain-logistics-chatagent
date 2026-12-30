

import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
import pandas as pd

script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent[0]

load_dotenv(project_root / ".env")

dataset_path = project_root / "data" / "raw" / "dynamic_supply_chain_logistics_dataset.csv"



db_host = os.getenv("SQL_SERVER_HOST")
db_port = os.getenv("SQL_SERVER_PORT")
db_username = os.getenv("SQL_USERNAME")
db_password = os.getenv("SQL_PASSWORD")



# 1. load the dataset

# 2. only read certain cols / features from the dataset

# 3. change the name of the cols to more readable db friendly names

# 4. create connection to the legacy db

# 5. create a table in the legacy db if not present 

# 6. insert the data into the legacy db table
