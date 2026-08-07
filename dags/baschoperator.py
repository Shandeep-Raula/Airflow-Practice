import sqlite3
from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator


@dag(dag_id="Pipeline_Operator")
def operator_dag():

    bash = BashOperator(
        task_id="bash_task",
        bash_command="echo Hello, World!"
    )

    @task(task_id="load_sql")
    def run_sql():
        db_path = "opt/airflow/airflow.db"
        conn=sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS my_table (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL   
            """
        )

        cursor.execute(
            """
            INSERT INTO my_table (name, age)
            VALUES ('John Doe', 30)
            """
        )

        cursor.commit()
        print("SQL task completed successfully.")

        cursor.execute("SELECT * FROM my_table")
        rows = cursor.fetchall()

        print("Data in my_table:")


        bash >> run_sql


init = operator_dag()