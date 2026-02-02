# Multi-Platform Drone Data Pipeline

End-to-end data engineering pipeline to ingest, process, validate,
and analyze drone telemetry data.

## Tools & Technologies
- Python, PySpark
- SQL
- Apache Airflow
- Power BI

## Pipeline Flow
Raw Data  ETL  Validation  Analytics  Visualization

## Key Highlights
- Multi-source ingestion
- Data quality checks
- Scalable batch processing

## Running with Airflow 🔧
- Install Airflow (recommended: use WSL or a virtual environment on Windows). Example install (Linux/WSL/macOS):
  - python -m pip install 'apache-airflow==2.7.1' --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.7.1/constraints-3.11.txt"
- PowerShell (set AIRFLOW_HOME):
  - setx AIRFLOW_HOME "%USERPROFILE%\\airflow"
  - Restart the terminal
- Initialize and run Airflow:
  - airflow db init
  - airflow users create -u admin -p admin -r Admin -e admin@example.com -f Admin -l User
  - airflow webserver -p 8080
  - airflow scheduler
- Place DAG files in the `dags/` folder. A ready-to-run pandas DAG is included at `dags/drone_pipeline_pandas_dag.py` which calls `pandas_etl.run_etl()`.
- To test the DAG task locally:
  - cd E:\\drone-data-pipeline
  - airflow tasks test drone_data_pipeline_pandas run_pandas_etl 2025-01-02

