

import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
import pandas as pd

script_dir = Path(__file__).resolve().parent
project_root = script_dir.parent

load_dotenv(project_root / ".env")

dataset_path = project_root / "data" / "raw" / "dynamic_supply_chain_logistics_dataset.csv"



db_host = os.getenv("SQL_SERVER_HOST")
db_port = os.getenv("SQL_SERVER_PORT")
db_username = os.getenv("SQL_USERNAME")
db_password = os.getenv("SQL_PASSWORD")



# 1. load the dataset
print(f"Loading dataset from {dataset_path}...")
df = pd.read_csv(dataset_path)
print(df.head())

# 2. only read certain cols / features from the dataset

legacy_mapping = {
    'timestamp': 'TS_UTC',
    'vehicle_gps_latitude': 'V_LAT',
    'vehicle_gps_longitude': 'V_LON',
    'iot_temperature': 'IOT_TEMP_VAL_C',
    'cargo_condition_status': 'CGO_COND_CD',
    'risk_classification': 'RISK_CLS_TXT',
    'delay_probability': 'DELAY_PROB_DEC',
    'port_congestion_level': 'PRT_CNG_LVL',
    'route_risk_level': 'RT_RSK_IDX'
}


# 3. change the name of the cols to more like legacy system names

cols_to_keep = list(legacy_mapping.keys())
df_legacy = df[cols_to_keep].rename(columns=legacy_mapping)
df_legacy["SYS_INGEST_FLAG"] = "Y"  # add a new column to indicate that this data has been ingested into the legacy system

print(f"Transformed dataset for legacy db:\n{df_legacy.head()}")

# 4. create connection to the legacy db

connection_url = URL.create(
    "mssql+pymssql",
    username="sa",
    password=db_password,
    host=db_host,
    port=db_port,
    database="master",
)
engine = create_engine(connection_url)

# 5. create a table in the legacy db if not present 
table_name = "TBL_SC_FLET_HIST_RAW"
print(f"Ingesting into legacy db table {table_name}. This may take a while depending on the size of the dataset...")

# 6. insert the data into the legacy db table
df_legacy.to_sql(table_name, engine, if_exists='replace', index=False)
print(f"Data ingested into legacy db table {table_name} successfully.")
