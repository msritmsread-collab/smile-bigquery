import os
from google.cloud import bigquery
from google.oauth2 import service_account

def load_table_dataframe_config(key_path, project_id, table_id, data, write_type):
    credentials = service_account.Credentials.from_service_account_file(key_path)
    client = bigquery.Client(credentials=credentials, project=project_id)
    job_config = bigquery.LoadJobConfig(write_disposition=write_type)
    job = client.load_table_from_dataframe(data, table_id, job_config=job_config)
    job.result()
    data = client.get_table(table_id)
    return data