import datetime
import logging
from airflow import DAG
from airflow.operators.python import PythonOperator


"Two Component every dag have, "


def greet():
    logging.info('Hello World!')

def check_ratio():
    logging.info("check_ratio")

dag = DAG("Dag_name", start_date=datetime.datetime.now() )

greet_task = PythonOperator(
    task_id= "greet_task",
    python_callable =greet,
    dag=dag
)

