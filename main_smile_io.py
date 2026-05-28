import datetime as dt, pandas as pd, os
from dotenv import load_dotenv
from Load_DF_to_BigQuery import load_table_dataframe_config
from smile_io import SmileAPI

load_dotenv()

param = {
    "msread": {
        "token": os.getenv("SMILE_MSREAD_TOKEN"),
        "type": ["points_transactions", "customers"]
    },
    "auri": {
        "token": os.getenv("SMILE_AURI_TOKEN"),
        "type": ["points_transactions", "customers"]
    }
}

yesterday = (dt.datetime.now() - dt.timedelta(days=1)).date().strftime("%Y-%m-%d")
today = dt.date.today().strftime('%Y-%m-%d')
path = os.path.dirname(os.path.abspath(__file__))

def main(updated_at_min, today, brand, token, data_type, key_path):
    smile_api = SmileAPI(token, updated_at_min, data_type)
    data = smile_api.fetch_data()
    data = data[pd.to_datetime(data.updated_at) < today]
    cred_path = os.path.join(key_path, "BigQuery_Credential.json")
    load_table_dataframe_config(
        cred_path,
        'msr-msia-sales-analysis',
        f'msr-msia-sales-analysis.Smile_io.{brand}_{data_type}',
        data,
        "WRITE_APPEND"
    )
    print(f"Smile_io.{brand}_{data_type}... Done Upload")

os.chdir(path)
for i in param.keys():
    main(yesterday, today, i, param[i]["token"], param[i]["type"][0], path)
    main(yesterday, today, i, param[i]["token"], param[i]["type"][1], path)