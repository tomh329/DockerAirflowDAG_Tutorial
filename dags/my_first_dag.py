from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator



default_args = {
    "owner": "airflow",
    "retries": 5,
    "retry_delay": timedelta(minutes=2)
}


with DAG(
    dag_id="my_first_dag_v4",
    default_args=default_args,
    description="My first DAG",
    start_date=datetime(2023, 7, 29)
) as dag:

    task1 = BashOperator(
        task_id="first_task",
        bash_command="echo 'Hello, World! This is my first task'"
    )

    task2 = BashOperator(
        task_id="second_task",
        bash_command="echo 'Im the second task'"
    )

    task3 = BashOperator(
        task_id="third_task",
        bash_command="echo 'Hey im task 3 at the same time as task 2'"
    )

    #task1.set_downstream(task2)
    #task1.set_downstream(task3)

    task1 >> [task2, task3]