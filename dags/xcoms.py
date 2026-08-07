from airflow.sdk import dag, task


@dag(dag_id="pipeline_XCOM")
def taskflow_xcom():

    @tash
    def generate_data():
        print("Generating data...")
        return {"data": [1, 2, 3, 4, 5]}


    @task
    def process_data(data:dict ):
        print("Processing data...")
        processed_data = [x * 2 for x in data]
        return {"processed_data": processed_data}


    pulled_matrix = generate_data()
    process_data(pulled_matrix)


taskflow_xcom()