from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def extract():
    print("Extract successful")

def transform():
    print("Transform successful")

def load():
    print("Load successful")

with DAG(
    dag_id="sample_etl_dag",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    t1 = PythonOperator(task_id="extract", python_callable=extract)
    t2 = PythonOperator(task_id="transform", python_callable=transform)
    t3 = PythonOperator(task_id="load", python_callable=load)

    t1 >> t2 >> t3