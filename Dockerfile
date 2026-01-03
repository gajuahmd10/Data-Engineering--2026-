FROM apache/airflow:2.9.0-python3.10

USER airflow
RUN pip install --no-cache-dir pandas requests boto3


