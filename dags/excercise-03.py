import os, logging, datetime
from airflow.operators.python import  PythonOperator
from airflow import  DAG


def hello_world():
    logging.info('Hello World!')

def current_time():
    logging.info(f"current time: {datetime.datetime.utcnow().isoformat()}")

def working_dir():
    logging.info(f"working dir: {os.getcwd()}")

def complete():
    logging.info("congrats! your first multitask pipeline is completed")

dag = DAG("multitask",
          schedule_interval="@hourly",
          start_date= datetime.datetime.now()- datetime.timedelta(days=1))

hello_task = PythonOperator(task_id="hello_world",
                            python_callable=hello_world,
                            dag=dag)

currentTime_task = PythonOperator(task_id ="current_time",
                                  python_callable=current_time,
                                  dag=dag)

working_task = PythonOperator(task_id="working_task",
                            python_callable=working_dir,
                            dag=dag)

complete_task = PythonOperator(task_id="completed",
                            python_callable=complete,
                            dag=dag)

hello_task >> currentTime_task
hello_task >> working_task
currentTime_task >> complete_task
working_task >> complete_task
