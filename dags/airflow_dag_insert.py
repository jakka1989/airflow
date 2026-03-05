from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from insert_data import insert_data

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1),
    "retries": 1
}

with DAG(
    dag_id="insert_db_data",
    default_args=default_args,
    schedule_interval=None,
    catchup=False
) as dag:

    insert_task = PythonOperator(
        task_id="insert_into_db",
        python_callable=insert_data
    )

    insert_task
