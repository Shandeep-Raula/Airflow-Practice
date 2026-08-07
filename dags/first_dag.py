from airflow.sdk import dag, task

@dag(dag_id="pipeline_1")
def first_dag():

    @task(task_id="task_1")
    def task_1():
        print("task_1")

    @task(task_id="task_2")
    def task_2():
        print("task_2 ")

    @task(task_id="task_3")
    def task_3():
        print("task_3 ")

    t1 = task_1()
    t2 = task_2()
    t3 = task_3()

    t1 >> t2 >> t3


demo_initializer = first_dag()