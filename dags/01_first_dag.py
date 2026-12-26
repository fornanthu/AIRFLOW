from airflow.sdk import dag, task

@dag(dag_id="Dag_Versioning",)

def Dag_Versioning():
    @task.python
    def first_task():
        print("this is my first task")

    @task.python
    def second_task():
        print("this is my second task")

    @task.python
    def third_task():
        print("This is my final task.")

    @task.python
    def fourth_task():
        print("This is my final task.")

    @task.python
    def fifth_task():
        print("This is my final task. DAG is now complete")

    # Defining Task Dependencies
    first = first_task()
    second = second_task()
    third = third_task()
    fourth = fourth_task()  
    fifth = fifth_task()

    first >> second >> third >> fourth >> fifth

# Register the tag, instanstiating or calling

Dag_Versioning()