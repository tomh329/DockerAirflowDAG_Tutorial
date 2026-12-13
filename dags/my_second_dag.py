from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


default_args={
        "owner": "airflow",
        "retries": 5,
        "retry_delay": timedelta(minutes=5)
    }


def greet():
    print("Hello, my name is TEST! Im XX years old.")



with DAG(
    default_args=default_args,
    dag_id="my_second_dag",
    description="My second DAG",
    start_date=datetime(2024, 7, 29)
) as dag:
    

    task1 = PythonOperator(
        task_id="greet",
        python_callable=greet
    )