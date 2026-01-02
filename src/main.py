"""Main entry point for console todo application."""

from todo_manager import TodoManager


def display_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo List Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete")
    print("6. Exit")
    print("=" * 22)


def get_menu_choice() -> int | None:
    """
    Get and validate user menu choice.

    Returns:
        Integer 1-6 if valid, None if invalid
    """
    try:
        choice = int(input("Enter your choice (1-6): "))
        if 1 <= choice <= 6:
            return choice
        else:
            print("Error: Invalid option. Please try again.")
            return None
    except ValueError:
        print("Error: Invalid option. Please try again.")
        return None


def handle_add_task(manager: TodoManager) -> None:
    """
    Handle adding a new task.

    Args:
        manager: TodoManager instance
    """
    title = input("Enter task title: ")
    description = input(
        "Enter task description (optional, press Enter to skip): "
    )

    try:
        task = manager.add_task(title, description)
        print(f"Success: Task created with ID {task.id}.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_tasks(manager: TodoManager) -> None:
    """
    Handle viewing all tasks.

    Args:
        manager: TodoManager instance
    """
    tasks = manager.get_all_tasks()

    if not tasks:
        print("\n=== Your Tasks ===")
        print("No tasks found.")
        print("=" * 18)
        return

    print("\n=== Your Tasks ===\n")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"ID: {task.id} | {status} {task.title}")
        print(f"Description: {task.description}\n")
    print("=" * 18)


def handle_toggle_complete(manager: TodoManager) -> None:
    """
    Handle toggling task completion status.

    Args:
        manager: TodoManager instance
    """
    try:
        task_id = int(input("Enter task ID to mark as complete/incomplete: "))
    except ValueError:
        print("Error: Invalid ID format. Please enter a number.")
        return

    # Check if task exists first to provide appropriate message
    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task ID {task_id} not found.")
        return

    # Toggle and provide status-specific message
    was_completed = task.completed
    manager.toggle_complete(task_id)

    if was_completed:
        print(f"Success: Task {task_id} marked as incomplete.")
    else:
        print(f"Success: Task {task_id} marked as complete.")


def handle_update_task(manager: TodoManager) -> None:
    """
    Handle updating task title and/or description.

    Args:
        manager: TodoManager instance
    """
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid ID format. Please enter a number.")
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task ID {task_id} not found.")
        return

    # Show current values and prompt for new ones
    print(f"\nCurrent title: {task.title}")
    new_title = input("Enter new title (or press Enter to keep current): ").strip()

    print(f"Current description: {task.description}")
    new_description = input(
        "Enter new description (or press Enter to keep current): "
    ).strip()

    # Determine what to update
    title_to_update = new_title if new_title else None
    description_to_update = new_description if new_description else None

    # Check if anything to update
    if title_to_update is None and description_to_update is None:
        print("No changes made.")
        return

    try:
        success = manager.update_task(task_id, title_to_update, description_to_update)
        if success:
            print(f"Success: Task {task_id} updated.")
        else:
            print(f"Error: Task ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_delete_task(manager: TodoManager) -> None:
    """
    Handle deleting a task with confirmation.

    Args:
        manager: TodoManager instance
    """
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid ID format. Please enter a number.")
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task ID {task_id} not found.")
        return

    # Prompt for confirmation
    confirmation = input(
        f"Are you sure you want to delete task {task_id}? (yes/no): "
    ).lower()

    if confirmation == "yes":
        success = manager.delete_task(task_id)
        if success:
            print(f"Success: Task {task_id} deleted.")
        else:
            print(f"Error: Task ID {task_id} not found.")
    else:
        print("Delete cancelled.")


def main() -> None:
    """Main function with CLI loop."""
    manager = TodoManager()

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice is None:
            continue

        if choice == 1:
            handle_add_task(manager)
        elif choice == 2:
            handle_view_tasks(manager)
        elif choice == 3:
            handle_update_task(manager)
        elif choice == 4:
            handle_delete_task(manager)
        elif choice == 5:
            handle_toggle_complete(manager)
        elif choice == 6:
            print("\nThank you for using Todo List! Goodbye.")
            break


if __name__ == "__main__":
    main()
