from airflow.sdk import dag, task

@dag(dag_id="Dag_Operators",)

def Dag_Operators():
    @task.python
    def first_task():
        print("this is my first task")

    @task.python
    def second_task():
        print("this is my second task")

    @task.python
    def third_task():
        print("This is my final task.")

    @task.bash
    def bash_task():
        return "echo 'This is my bash task.'"

    # Defining Task Dependencies
    first = first_task()
    second = second_task()
    third = third_task()
    bash = bash_task()

    first >> second >> bash >> third

# Register the tag, instanstiating or calling

Dag_Operators()