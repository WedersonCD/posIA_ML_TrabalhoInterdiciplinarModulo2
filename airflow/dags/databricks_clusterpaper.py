import pendulum

from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from airflow.sdk import dag, task


@dag(
    schedule=None,
    start_date=pendulum.datetime(2026, 7, 16, tz="UTC"),
    catchup=False,
    tags=["clusterPaperIFG","dbt"],
)
def databricks_clusterpaperifg():

    create_clusterpaperifg_base = DatabricksRunNowOperator (
        task_id="create_clusterpaperifg_base",
        databricks_conn_id='DATABRICKS_DBT',
        job_id='562338284560889',
        wait_for_termination=True,
    )

    create_clusterpaperifg_feature_source = DatabricksRunNowOperator (
        task_id="create_clusterpaperifg_feature_source",
        databricks_conn_id='DATABRICKS_DBT',
        job_id='1062362628451133',
        wait_for_termination=True,
    )

    create_clusterpaperifg_feature = DatabricksRunNowOperator (
        task_id="create_clusterpaperifg_feature",
        databricks_conn_id='DATABRICKS_DBT',
        job_id='326906884230578',
        wait_for_termination=True,
    )

    train_clusterpaperifg_manual = DatabricksRunNowOperator (
        task_id="train_clusterpaperifg_manual",
        databricks_conn_id='DATABRICKS_DBT',
        job_id='1081604344192699',
        wait_for_termination=True,
    )

    train_clusterpaperifg_minisom = DatabricksRunNowOperator (
        task_id="train_clusterpaperifg_minisom",
        databricks_conn_id='DATABRICKS_DBT',
        job_id='11689824356515',
        wait_for_termination=True,
    )

    (
        create_clusterpaperifg_base >>
        create_clusterpaperifg_feature_source >>
        create_clusterpaperifg_feature >> [
            train_clusterpaperifg_manual,
            train_clusterpaperifg_minisom,
        ]
    )