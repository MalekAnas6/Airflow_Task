from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime
from datetime import timedelta
import random

def welcome_message():
    print("Welcome to Airflow, Malek")

def generate_random_number():
    number = random.randint(1, 1000)
    with open("/tmp/random.txt", "w") as f:
        f.write(str(number))
    print(f"Random number {number} saved to /tmp/random.txt")

with DAG(
    dag_id="airflow_depi_task",
    start_date=datetime(2025, 10, 2),
    schedule_interval=timedelta(minutes=1),
    catchup=False
    ) as dag:

    print_date = BashOperator(
        task_id="print_date",
        bash_command="date"
    )
    
    welcome = PythonOperator(
        task_id="welcome_message",
        python_callable=welcome_message
    )

    random_number = PythonOperator(
        task_id="random_number",
        python_callable=generate_random_number
    )

    print_date >> welcome >> random_number