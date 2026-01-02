"""Task dataclass for todo application."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier, auto-assigned, immutable
        title: Task title, required, non-empty
        description: Optional task description
        completed: Completion status, False = incomplete, True = complete
    """

    id: int
    title: str
    description: str
    completed: bool = False
