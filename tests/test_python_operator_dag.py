from airflow.dag_processing.dagbag import DagBag

DAG_ID = "my_dag_wit_python_operator_v6"


class FakeTaskInstance:
    """Ersetzt die echte Task-Instanz und merkt sich, was per XCom gepusht wird."""

    def __init__(self, xcoms=None):
        self.xcoms = xcoms or {}

    def xcom_push(self, key, value):
        self.xcoms[key] = value

    def xcom_pull(self, task_ids, key):
        return self.xcoms[key]


def lade_dag():
    dag_bag = DagBag(dag_folder="dags")
    return dag_bag.dags[DAG_ID]


def test_get_age_liefert_26():
    task = lade_dag().get_task("get_age")
    ti = FakeTaskInstance()

    task.python_callable(ti=ti)

    assert ti.xcoms["age"] == 26


def test_greet_wartet_auf_name_und_alter():
    task = lade_dag().get_task("greet")
    assert task.upstream_task_ids == {"get_name", "get_age"}


def test_greet_gibt_begruessung_aus(capsys):
    task = lade_dag().get_task("greet")
    ti = FakeTaskInstance({"first_name": "Jerry", "last_name": "Smith", "age": 26})

    task.python_callable(ti=ti)

    ausgabe = capsys.readouterr().out
    assert "Jerry Smith" in ausgabe
    assert "26 years old" in ausgabe
