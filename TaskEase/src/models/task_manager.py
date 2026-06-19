from task import Task
from task_repository import TaskRepository


class TaskManager:

    def __init__(self, csv_file):
        self.repo = TaskRepository(csv_file)
        self.tasks = self.repo.load_all()

    def save(self):
        self.repo.save_all(self.tasks)

    def get_next_id(self):
        if not self.tasks:
            return 1
        return max(task.task_id for task in self.tasks) + 1

    def add_task(self, title, description="", due_date=None):
        task = Task(
            task_id=self.get_next_id(),
            title=title,
            description=description,
            due_date=due_date,
            status="todo"
        )

        self.tasks.append(task)
        self.save()

    def remove_task(self, task_id):
        self.tasks = [
            t for t in self.tasks
            if t.task_id != task_id
        ]
        self.save()

    def edit_task(
        self,
        task_id,
        title=None,
        description=None,
        due_date=None
    ):
        for task in self.tasks:

            if task.task_id == task_id:

                if title:
                    task.title = title

                if description is not None:
                    task.description = description

                if due_date is not None:
                    task.due_date = due_date

                self.save()
                return True

        return False

    def update_status(self, task_id, status):

        if status not in Task.ALLOWED_STATUS:
            raise ValueError("Invalid status")

        for task in self.tasks:

            if task.task_id == task_id:
                task.status = status
                self.save()
                return True

        return False

    def list_tasks(self):

        if not self.tasks:
            print("No tasks found.")
            return

        for task in self.tasks:
            print(
                f"[{task.task_id}] "
                f"{task.title} | "
                f"{task.status} | "
                f"{task.description}"
            )