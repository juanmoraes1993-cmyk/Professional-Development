class Task:
    ALLOWED_STATUS = ("todo", "in_progress", "done")

    def __init__(
        self,
        task_id,
        title,
        description="",
        due_date=None,
        status="todo"
    ):
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        if status not in self.ALLOWED_STATUS:
            raise ValueError(
                f"Status must be one of {self.ALLOWED_STATUS}"
            )

        self.task_id = task_id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status