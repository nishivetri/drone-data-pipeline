"""Airflow DAG to run the pandas-based ETL locally.

This DAG calls the `run_etl` function from `pandas_etl.py` using a PythonOperator.
"""
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

from pandas_etl import run_etl

with DAG(
    dag_id='drone_data_pipeline_pandas',
    start_date=datetime(2025, 1, 1),
    schedule_interval='@daily',
    catchup=False,
    tags=['drone', 'pandas']
) as dag:

    run_pandas_etl = PythonOperator(
        task_id='run_pandas_etl',
        python_callable=run_etl
    )

    run_pandas_etl
