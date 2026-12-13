from airflow.dag_processing.dagbag import DagBag


def lade_dags():
    return DagBag(dag_folder="dags")


def test_dags_wurden_gefunden():
    dag_bag = lade_dags()
    assert len(dag_bag.dags) == 8, "Im Ordner dags/ wurde kein DAG gefunden"


def test_keine_importfehler():
    dag_bag = lade_dags()
    assert dag_bag.import_errors == {}, f"Importfehler: {dag_bag.import_errors}"


def test_jeder_dag_hat_tasks():
    dag_bag = lade_dags()
    for dag_id, dag in dag_bag.dags.items():
        assert len(dag.tasks) > 0, f"{dag_id} hat keine Tasks"
