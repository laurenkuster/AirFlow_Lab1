from datetime import datetime, timedelta

from airflow import DAG
from airflow import configuration as conf

try:
    from airflow.operators.python import PythonOperator
except Exception:
    from airflow.operators.python_operator import PythonOperator

from src.lab import load_data, data_preprocessing, build_save_model, load_model_elbow


# allow passing objects between tasks
conf.set("core", "enable_xcom_pickling", "True")

default_args = {
    "owner": "student",
    "start_date": datetime(2023, 1, 1),
    "retries": 0,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "Airflow_Lab1",
    default_args=default_args,
    description="ML pipeline",
    schedule_interval=None,
    catchup=False,
)

load_data_task = PythonOperator(
    task_id="load_data_task",
    python_callable=load_data,
    dag=dag,
)

data_preprocessing_task = PythonOperator(
    task_id="data_preprocessing_task",
    python_callable=data_preprocessing,
    op_args=[load_data_task.output],
    dag=dag,
)

build_save_model_task = PythonOperator(
    task_id="build_save_model_task",
    python_callable=build_save_model,
    op_args=[data_preprocessing_task.output, "model.sav"],
    dag=dag,
)

load_model_task = PythonOperator(
    task_id="load_model_task",
    python_callable=load_model_elbow,
    op_args=["model.sav", build_save_model_task.output],
    dag=dag,
)

load_data_task >> data_preprocessing_task >> build_save_model_task >> load_model_task
