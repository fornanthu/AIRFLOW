from airflow.sdk import dag, task

@dag(dag_id="First_dag_by_Nantha",)

def First_dag_by_Nantha():
    @task.python
    def first_task():
        print("this is my first task")

    @task.python
    def second_task():
        print("this is my second task")

    @task.python
    def third_task():
        print("This is my final task. DAG is now complete")

    # Defining Task Dependencies
    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third

# Register the tag, instanstiating or calling

First_dag_by_Nantha()