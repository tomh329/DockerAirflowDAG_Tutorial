from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "airflow",
    "retries": 5,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="my_dag_with_catchup_and_backfill_v2",
    default_args=default_args,
    description="My first DAG with catchup and backfill",
    start_date=datetime(2026, 10, 29),
    schedule="@daily",
    catchup=False
) as dag:

    task1 = BashOperator(
        task_id="task1",
        bash_command="echo Hello, World!"
    )

# um einen Backfill zu starten, muss man die folgenden Befehl verwenden:
# docker ps für die ID des Scheduler Containers
# docker exec -it IdDesSchedulerContainer bash (um in den Container zu gelangen)
# airflow backfill create --dag-id my_dag_with_catchup_and_backfill_v2 --from-date 2026-12-01 --to-date 2026-12-08
# exit (um den Container zu verlassen)