import csv
from task import Task


class TaskRepository:

    def __init__(self, csv_file):
        self.csv_file = csv_file

    def load_all(self):

        tasks = []

        try:
            with open(self.csv_file, "r", newline="", encoding="utf-8") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    task = Task(
                        task_id=int(row["task_id"]),
                        title=row["title"],
                        description=row["description"],
                        due_date=row["due_date"],
                        status=row["status"]
                    )

                    tasks.append(task)

        except FileNotFoundError:
            pass

        return tasks

    def save_all(self, tasks):

        with open(self.csv_file, "w", newline="", encoding="utf-8") as file:

            fieldnames = [
                "task_id",
                "title",
                "description",
                "due_date",
                "status"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for task in tasks:

                writer.writerow({
                    "task_id": task.task_id,
                    "title": task.title,
                    "description": task.description,
                    "due_date": task.due_date,
                    "status": task.status
                })