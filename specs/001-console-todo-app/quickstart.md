# Quickstart Guide: Console Todo Application

**Feature**: Console Todo Application
**Branch**: 001-console-todo-app
**Date**: 2025-12-31
**Purpose**: Setup instructions, running the application, and feature demonstration for Phase I

## Overview

This guide walks you through setting up the Python environment, running the console todo application, and using all five core features. Designed for Phase I validation - demonstrating AI-generated code via Claude Code following strict spec-driven development.

## Prerequisites

### Required

- **Python 3.13 or higher**: Check version with `python --version` or `python3 --version`
- **UV**: Python package/environment manager
- **Terminal/Console**: Command-line access (Windows CMD/PowerShell, macOS/Linux Terminal)

### Optional

- **Git**: For cloning the repository (if not already downloaded)
- **Code editor**: For viewing source code (VS Code, PyCharm, etc.) - viewing only, no manual editing allowed

## Installation

### 1. Verify Python Version

```bash
python --version
# or
python3 --version
```

**Expected**: Python 3.13.0 or higher

**If Python 3.13 not installed**:
- Download from https://www.python.org/downloads/
- Select version 3.13 or later
- Follow installation instructions for your operating system

### 2. Install UV (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verify installation**:
```bash
uv --version
```

**Alternative**: See https://docs.astral.sh/uv/getting-started/installation/ for other installation methods

### 3. Navigate to Project Directory

```bash
cd /path/to/Todo-App-Phase-1
```

**Verify you're in the right directory**:
```bash
ls
# Should see: src/, specs/, .specify/, CLAUDE.md, README.md, etc.
```

### 4. Create Virtual Environment with UV

```bash
uv venv
```

**Expected output**: Creates `.venv/` directory

### 5. Activate Virtual Environment

**macOS/Linux**:
```bash
source .venv/bin/activate
```

**Windows (CMD)**:
```bash
.venv\Scripts\activate.bat
```

**Windows (PowerShell)**:
```bash
.venv\Scripts\Activate.ps1
```

**Verify activation**: Command prompt should show `(.venv)` prefix

### 6. Install Dependencies (if any)

```bash
uv pip install -e .
```

**Note**: Phase I uses Python standard library only, so no external dependencies to install. This step prepares the environment for potential future dependencies.

## Running the Application

### Start the Todo Application

```bash
python src/main.py
# or
python3 src/main.py
```

**Expected output**: Main menu appears

```
=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6):
```

### Exit the Application

- Select option `6` from the main menu
- Or use `Ctrl+C` to force quit (not recommended, use Exit option for clean shutdown)

## Feature Demonstration

This section demonstrates all five Phase I features in a typical workflow.

### Feature 1: Add Task

**User Story**: Create new tasks with title and optional description

**Steps**:
1. Run application: `python src/main.py`
2. Select option `1` (Add Task)
3. Enter title: `Buy groceries`
4. Enter description: `Milk, eggs, bread` (or press Enter to skip)
5. Verify success message: `Success: Task created with ID 1.`

**Example**:
```
Enter your choice (1-6): 1

Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Success: Task created with ID 1.
```

**Try**:
- Create a task with no description (press Enter when prompted)
- Try to create a task with empty title (should show error)

**Expected Behavior**:
- Each task gets unique auto-incremented ID starting from 1
- Title is required (non-empty)
- Description is optional (can be empty)
- Success message confirms task creation with ID

---

### Feature 2: View Tasks

**User Story**: See all tasks with IDs, titles, descriptions, and completion status

**Steps**:
1. From main menu, select option `2` (View Tasks)
2. View list of all tasks
3. Note status indicators: `[ ]` = incomplete, `[x]` = complete
4. Return to main menu

**Example** (with 3 tasks):
```
Enter your choice (1-6): 2

=== Your Tasks ===

ID: 1 | [ ] Buy groceries
Description: Milk, eggs, bread

ID: 2 | [ ] Call dentist
Description: Schedule appointment

ID: 3 | [ ] Finish report
Description:

==================
```

**Example** (empty list):
```
Enter your choice (1-6): 2

=== Your Tasks ===
No tasks found.
==================
```

**Expected Behavior**:
- All tasks displayed in creation order
- Each task shows ID, status (`[ ]` or `[x]`), title, description
- Empty description still shown (blank line)
- If no tasks, displays "No tasks found"

---

### Feature 3: Update Task

**User Story**: Modify task title or description

**Steps**:
1. From main menu, select option `3` (Update Task)
2. Enter task ID to update: `1`
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)
5. Verify success message: `Success: Task 1 updated.`

**Example**:
```
Enter your choice (1-6): 3

Enter task ID to update: 1
Enter new title (or press Enter to keep current: "Buy groceries"): Buy groceries and pharmacy items
Enter new description (or press Enter to keep current: "Milk, eggs, bread"): Milk, eggs, bread, aspirin
Success: Task 1 updated.
```

**Try**:
- Update only title (press Enter for description)
- Update only description (press Enter for title)
- Try updating non-existent ID (should show error)
- Try updating with empty title (should show error)

**Expected Behavior**:
- Shows current values as prompts
- Press Enter keeps current value
- Providing new value updates that field
- Cannot set title to empty
- Task ID and completion status unchanged

---

### Feature 4: Delete Task

**User Story**: Remove tasks no longer needed

**Steps**:
1. From main menu, select option `4` (Delete Task)
2. Enter task ID to delete: `2`
3. Confirm deletion: `yes`
4. Verify success message: `Success: Task 2 deleted.`
5. View tasks to confirm task 2 is gone

**Example**:
```
Enter your choice (1-6): 4

Enter task ID to delete: 2
Are you sure you want to delete this task? (yes/no): yes
Success: Task 2 deleted.
```

**Example** (cancellation):
```
Enter task ID to delete: 3
Are you sure you want to delete this task? (yes/no): no
Deletion cancelled.
```

**Try**:
- Cancel deletion by entering `no` or anything other than `yes`
- Try deleting non-existent ID (should show error)
- Delete all tasks and verify empty list message

**Expected Behavior**:
- Confirmation required (`yes` or `y` case-insensitive)
- Task permanently removed from memory
- ID gap created (e.g., if delete ID 2, next task created will be ID 4)
- No "undo" - deletion is permanent

---

### Feature 5: Mark Task as Complete

**User Story**: Toggle task completion status

**Steps**:
1. From main menu, select option `5` (Mark Task as Complete)
2. Enter task ID: `1`
3. Verify success message: `Success: Task 1 marked as complete.`
4. View tasks to see status changed from `[ ]` to `[x]`
5. Repeat to toggle back to incomplete

**Example** (mark complete):
```
Enter your choice (1-6): 5

Enter task ID to mark as complete/incomplete: 1
Success: Task 1 marked as complete.
```

**View after marking complete**:
```
Enter your choice (1-6): 2

=== Your Tasks ===

ID: 1 | [x] Buy groceries
Description: Milk, eggs, bread

==================
```

**Example** (toggle back to incomplete):
```
Enter your choice (1-6): 5

Enter task ID to mark as complete/incomplete: 1
Success: Task 1 marked as incomplete.
```

**Try**:
- Toggle same task multiple times (complete → incomplete → complete)
- Try marking non-existent ID (should show error)

**Expected Behavior**:
- Toggles between complete (`[x]`) and incomplete (`[ ]`)
- No limit on number of toggles
- Only completion status changes (title, description unchanged)

---

## Complete Workflow Example

Here's a complete session demonstrating all features:

```bash
$ python src/main.py

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 1

Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Success: Task created with ID 1.

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 1

Enter task title: Call dentist
Enter task description (optional, press Enter to skip): Schedule appointment
Success: Task created with ID 2.

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 2

=== Your Tasks ===

ID: 1 | [ ] Buy groceries
Description: Milk, eggs, bread

ID: 2 | [ ] Call dentist
Description: Schedule appointment

==================

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 5

Enter task ID to mark as complete/incomplete: 1
Success: Task 1 marked as complete.

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 2

=== Your Tasks ===

ID: 1 | [x] Buy groceries
Description: Milk, eggs, bread

ID: 2 | [ ] Call dentist
Description: Schedule appointment

==================

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 3

Enter task ID to update: 2
Enter new title (or press Enter to keep current: "Call dentist"):
Enter new description (or press Enter to keep current: "Schedule appointment"): Schedule appointment for next week
Success: Task 2 updated.

=== Todo List Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit
======================
Enter your choice (1-6): 6

Thank you for using Todo List! Goodbye.
```

## Error Handling Examples

### Invalid Menu Option
```
Enter your choice (1-6): 99
Error: Invalid option. Please try again.
```

### Non-Numeric Input
```
Enter task ID to delete: abc
Error: Invalid ID format. Please enter a number.
```

### Task Not Found
```
Enter task ID to update: 999
Error: Task ID 999 not found.
```

### Empty Title
```
Enter task title:
Error: Title cannot be empty.
```

## Important Notes

### Data Persistence

**WARNING**: This is an in-memory application. All tasks are lost when you exit or close the terminal.

- No data is saved to disk
- Restarting the app = empty task list
- This is intentional per Phase I constraints
- Future phases may add persistence

### Known Limitations (By Design)

These are **intentional** Phase I constraints, not bugs:

- No data persistence (tasks lost on exit)
- No priorities, due dates, or tags
- No filtering, sorting, or search
- No undo/redo
- No multi-user support
- No automated tests (manual testing only)
- Single-session usage only

### Typical Usage

Expected scale: 10-100 tasks
- Performance optimized for <100 tasks
- All operations respond instantly (<1 second)
- No degradation up to hundreds of tasks

## Troubleshooting

### Python Version Issues

**Problem**: `python: command not found` or version < 3.13
**Solution**:
- Install Python 3.13+ from python.org
- Try `python3` instead of `python`
- Check `python3.13` or `python3.14` explicitly

### UV Not Found

**Problem**: `uv: command not found`
**Solution**:
- Install UV following https://docs.astral.sh/uv/
- Restart terminal after installation
- Verify with `uv --version`

### Virtual Environment Activation Failed

**Problem**: Activation script not found or permission denied
**Solution**:
- Windows: Run PowerShell as Administrator if permission denied
- Verify `.venv/` directory exists (run `uv venv` if not)
- Use correct activation script for your shell (see Installation section)

### Application Won't Start

**Problem**: `ModuleNotFoundError` or `ImportError`
**Solution**:
- Verify you're in project root directory (has `src/` folder)
- Check virtual environment is activated (`(.venv)` in prompt)
- Verify Python version: `python --version` (should be 3.13+)
- Try: `python3 src/main.py` instead of `python src/main.py`

### Tasks Not Saving

**Not a bug**: In-memory storage means tasks are lost on exit. This is intentional per Phase I design.

## Next Steps

After completing this quickstart:

1. **Review Code** (viewing only, no editing):
   - `src/models/task.py`: Task dataclass
   - `src/todo_manager.py`: Business logic
   - `src/main.py`: CLI interface

2. **Review Documentation**:
   - `specs/001-console-todo-app/spec.md`: Feature specification
   - `specs/001-console-todo-app/data-model.md`: Data structure details
   - `specs/001-console-todo-app/contracts/cli-interface.md`: Interface contract

3. **Constitution Compliance**: Verify this app meets Phase I constitution requirements (`.specify/memory/constitution.md`)

4. **Prepare for Phase II**: Task breakdown and implementation via `/sp.tasks` command

## Success Criteria Verification

Use this checklist to verify the application meets Phase I success criteria:

- [ ] **SC-001**: Complete full workflow (add, view, mark, update, delete) in under 2 minutes ✅
- [ ] **SC-002**: All operations work without crashes ✅
- [ ] **SC-003**: Invalid inputs show errors (not crashes) ✅
- [ ] **SC-004**: Task list readable in 80-character console ✅
- [ ] **SC-005**: Can create/complete/delete 100 tasks without issues ✅
- [ ] **SC-006**: Status indicators (`[ ]` / `[x]`) consistent and accurate ✅
- [ ] **SC-007**: Code generated by Claude Code, follows PEP 8, has type hints ✅

## References

- **Specification**: `specs/001-console-todo-app/spec.md`
- **Implementation Plan**: `specs/001-console-todo-app/plan.md`
- **Data Model**: `specs/001-console-todo-app/data-model.md`
- **CLI Contract**: `specs/001-console-todo-app/contracts/cli-interface.md`
- **Constitution**: `.specify/memory/constitution.md`
- **Python 3.13 Docs**: https://docs.python.org/3.13/
- **UV Documentation**: https://docs.astral.sh/uv/
