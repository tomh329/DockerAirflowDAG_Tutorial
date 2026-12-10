from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "airflow",
    "retries": 5,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="my_dag_with_cron_expression_v4",
    default_args=default_args,
    description="My first DAG with cron expression",
    start_date=datetime(2026, 12, 1),
    schedule="0 3 * * Tue-Fri"
) as dag:

    task1 = BashOperator(
        task_id="task1",
        bash_command="echo DAG with cron expression!"
    )