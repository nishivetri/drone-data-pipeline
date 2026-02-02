from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="drone_data_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    run_etl = BashOperator(
        task_id="run_spark_etl",
        bash_command="spark-submit spark_etl.py"
    )

    run_etl
