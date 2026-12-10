from airflow.decorators import dag, task
from datetime import datetime, timedelta


default_args = {
    "owner": "airflow",
    "retries": 5,
    "retry_delay": timedelta(minutes=5)
}


@dag(
    default_args=default_args,
    dag_id="my_dag_with_taskflow_api_v3",
    description="My first DAG with with taskflow API",
    start_date=datetime(2024, 7, 29)
)
def hello_world_etl():
    

    @task(multiple_outputs=True)
    def get_name():
        return {
            "first_name": "Jerry",
            "last_name": "Smith"
        }

    """ @task
    def get_first_name():
        return "Jerry"

    @task
    def get_last_name():
        return "Smith" """

    @task
    def get_age():
        return 26

    @task
    def greet(first_name, last_name, age):
        print(f"Hello, my name is {first_name} {last_name}! I'm {age} years old.")

    #first_name = get_first_name()
    #last_name = get_last_name()
    name_dict = get_name()
    age = get_age()
    greet(first_name=name_dict["first_name"], last_name=name_dict["last_name"], age=age)


greet_dag = hello_world_etl()