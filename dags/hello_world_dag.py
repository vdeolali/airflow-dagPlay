from datetime import datetime, timedelta
from airflow import DAG
# from airflow.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator

default_args ={
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 8, 18),
   # 'email': ['vikasd@att.net'],
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    'hello_world_dag',
    default_args=default_args,
    description='A simple tutorial DAG',
    schedule=timedelta(days=1)
    ) as dag:

    hello_task = BashOperator(
    task_id='hello_task',
    bash_command='echo "Hello World!@"'
    ) 

print ("hello world started")