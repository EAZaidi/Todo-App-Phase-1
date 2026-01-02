"""TodoManager class for managing todo tasks."""

from models.task import Task


class TodoManager:
    """Manages todo tasks with CRUD operations."""

    def __init__(self) -> None:
        """Initialize TodoManager with empty task list and ID counter."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with title and optional description.

        Args:
            title: Task title, must be non-empty
            description: Optional task description

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        if not title.strip():
            raise ValueError("Title cannot be empty.")

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
        )
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        return self._tasks

    def get_task_by_id(self, task_id: int) -> Task | None:
        """
        Find task by ID.

        Args:
            task_id: Task ID to find

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle task completion status.

        Args:
            task_id: Task ID to toggle

        Returns:
            True if task was found and toggled, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> bool:
        """
        Update task title and/or description.

        Args:
            task_id: Task ID to update
            title: New title (None to keep current)
            description: New description (None to keep current)

        Returns:
            True if task was found and updated, False otherwise

        Raises:
            ValueError: If title is provided but empty
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            task.title = title

        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete task by ID.

        Args:
            task_id: Task ID to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True
