from datetime import datetime, timedelta
from airflow import DAG
# from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

default_args ={
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 8, 14),
    'email': ['vikas.deolaliker@oracle.com'],
    'retry_delay': timedelta(minutes=5)
}

dag = DAG(
    'hello_world_dag',
    default_args=default_args,
    description='A simple tutorial DAG',
    schedule=timedelta(days=1)
    )

hello_task = BashOperator(
    task_id='hello_task',
    bash_command='echo "Hello, World!"',
    dag=dag
)
print("Hello, World! Dag is created")