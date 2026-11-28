#import packages

from datetime import timedelta
from airflow.models import DAG
from airflow.operators.bash_operator import BashOperator
from airflow.utils.dates import days_ago

#dag arguments

default_args = {
    'owner' : 'pathé diouf',
    'start_date' : days_ago(0),
    'email' : ['pathedjibril94diouf@gmail.com'],
    'email_on_failure' : True,
    'email_on_retry': True,
    'retries' : 1,
    'retry_delay' : timedelta(minutes=5),
}

#dag definition

dag = DAG(
    dag_id='ETL_toll_data',
    schedule=timedelta(days=1),
    default_args=default_args,
    description='Apache Airflow Final Assignment',
)

#task definitions

#define the task to unzip data
# créer un script bash pour l'extraction et l'executer dans airflow

unzip_data = BashOperator(
    task_id='unzip_data',
    bash_command=''' tar -xzvf /home/project/airflow/dags/finalassignment/tolldata.tgz \
                     -C /home/project/airflow/dags/finalassignment/ ''',
    dag=dag,
)

#define the task to extract data from csv file

extract_data_from_csv = BashOperator(
    task_id='extract_data_from_csv',
    bash_command=''' cut -d"," -f1-4 /home/project/airflow/dags/finalassignment/vehicle-data.csv \
                     > /home/project/airflow/dags/finalassignment/csv_data.csv ''',
    dag=dag,
)

#define a task to extract data from tsv file

extract_data_from_tsv = BashOperator(
    task_id='extract_data_from_tsv',
    bash_command=''' cut -f5-7 /home/project/airflow/dags/finalassignment/tollplaza-data.tsv \
                     > /home/project/airflow/dags/finalassignment/tsv_data.csv ''',
    dag=dag,
)

#define a task extract data from fixed width file

extract_data_from_fixed_width = BashOperator(
    task_id='extract_data_from_fixed_width',
    bash_command=''' cut -c 32- /home/project/airflow/dags/finalassignment/payment-data.txt \
                     > /home/project/airflow/dags/finalassignment/fixed_width_data.csv ''',
    dag=dag,
)

# define a task to consolidate data extracted from previous tasks

consolidate_data = BashOperator(
    task_id='consolidate_data',
    bash_command='''cd /home/project/airflow/dags/finalassignment/ && \
                    paste csv_data.csv tsv_data.csv fixed_width_data.csv > extracted-data.csv ''',
    dag=dag,
)

#define a task to transform the data

transform_data = BashOperator(
    task_id='transform_data',
    bash_command=''' tr "[:lower:]" "[:upper:]" < /home/project/airflow/dags/finalassignment/extracted-data.csv \
                     > /home/project/airflow/dags/finalassignment/staging/transformed_data.csv ''',
    dag=dag,
)

#define the task pipeline

(
    unzip_data >> extract_data_from_csv >> extract_data_from_tsv >> 
    extract_data_from_fixed_width >> consolidate_data >> transform_data
)
