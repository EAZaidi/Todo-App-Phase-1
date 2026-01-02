# CLI Interface Contract: Console Todo Application

**Feature**: Console Todo Application
**Branch**: 001-console-todo-app
**Date**: 2025-12-31
**Purpose**: Define the command-line interface contract including menu structure, inputs, outputs, and error handling

## Overview

This document specifies the CLI interface contract for the todo application. Since this is a console application (not a REST API or GraphQL service), the "contract" defines the interaction protocol between user and system through the command-line menu, input prompts, and output displays.

## Interface Type

**Type**: Interactive Console Menu
**Input Method**: stdin via `input()` function
**Output Method**: stdout via `print()` function
**Error Output**: stdout (errors displayed inline with prompts)
**Session**: Single continuous session until user selects Exit

## Menu Structure

### Main Menu

**Display Format**:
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

**Input**: Single digit 1-6
**Valid Options**: 1, 2, 3, 4, 5, 6
**Invalid Input Handling**: Display error "Error: Invalid option. Please try again." and re-display menu
**Navigation**: After completing any operation (except Exit), return to main menu

## Operation Contracts

### 1. Add Task

**Menu Selection**: Option 1

**Prompts**:
```
Enter task title: [user input]
Enter task description (optional, press Enter to skip): [user input]
```

**Inputs**:
- `title`: Required string, cannot be empty or whitespace-only
- `description`: Optional string, can be empty

**Success Output**:
```
Success: Task created with ID {id}.
```

**Error Cases**:
| Error Condition | Error Message |
|----------------|---------------|
| Title is empty or whitespace-only | `Error: Title cannot be empty.` |

**Postconditions**:
- New task created in memory with unique auto-incremented ID
- Task has provided title, description (or empty string), and completed=False
- Returns to main menu

**Example Session**:
```
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread
Success: Task created with ID 1.

=== Todo List Menu ===
...
```

---

### 2. View Tasks

**Menu Selection**: Option 2

**Prompts**: None (immediate display)

**Inputs**: None

**Success Output** (when tasks exist):
```
=== Your Tasks ===

ID: 1 | [ ] Buy groceries
Description: Milk, eggs, bread

ID: 2 | [x] Call dentist
Description: Schedule appointment

ID: 3 | [ ] Finish report
Description:

==================
```

**Output Format**:
- Header: `=== Your Tasks ===`
- For each task:
  - `ID: {id} | {status_indicator} {title}`
  - `Description: {description}` (show even if empty)
  - Blank line between tasks
- Footer: `==================`
- Status indicators: `[ ]` for incomplete, `[x]` for complete

**Empty List Output**:
```
=== Your Tasks ===
No tasks found.
==================
```

**Error Cases**: None (always succeeds, shows empty message if no tasks)

**Postconditions**:
- No state changes
- Returns to main menu

---

### 3. Update Task

**Menu Selection**: Option 3

**Prompts**:
```
Enter task ID to update: [user input]
Enter new title (or press Enter to keep current: "{current_title}"): [user input]
Enter new description (or press Enter to keep current: "{current_description}"): [user input]
```

**Inputs**:
- `task_id`: Required integer, must correspond to existing task
- `new_title`: Optional string, if empty/Enter keep current, if provided must be non-empty
- `new_description`: Optional string, if empty/Enter keep current, any value accepted

**Success Output**:
```
Success: Task {id} updated.
```

**Error Cases**:
| Error Condition | Error Message |
|----------------|---------------|
| task_id is not a number | `Error: Invalid ID format. Please enter a number.` |
| task_id not found | `Error: Task ID {id} not found.` |
| new_title is empty/whitespace after user chose to change it | `Error: Title cannot be empty.` |

**Postconditions**:
- Task title and/or description updated if user provided new values
- Task ID and completed status unchanged
- Returns to main menu

**Example Session**:
```
Enter task ID to update: 1
Enter new title (or press Enter to keep current: "Buy groceries"): Buy groceries and pharmacy items
Enter new description (or press Enter to keep current: "Milk, eggs, bread"): Milk, eggs, bread, aspirin
Success: Task 1 updated.
```

---

### 4. Delete Task

**Menu Selection**: Option 4

**Prompts**:
```
Enter task ID to delete: [user input]
Are you sure you want to delete this task? (yes/no): [user input]
```

**Inputs**:
- `task_id`: Required integer, must correspond to existing task
- `confirmation`: String, case-insensitive "yes" or "y" to confirm, anything else cancels

**Success Output**:
```
Success: Task {id} deleted.
```

**Cancelled Output**:
```
Deletion cancelled.
```

**Error Cases**:
| Error Condition | Error Message |
|----------------|---------------|
| task_id is not a number | `Error: Invalid ID format. Please enter a number.` |
| task_id not found | `Error: Task ID {id} not found.` |

**Postconditions**:
- If confirmed: Task removed from memory, ID gap created
- If cancelled: No state changes
- Returns to main menu

**Example Session**:
```
Enter task ID to delete: 2
Are you sure you want to delete this task? (yes/no): yes
Success: Task 2 deleted.
```

---

### 5. Mark Task as Complete

**Menu Selection**: Option 5

**Prompts**:
```
Enter task ID to mark as complete/incomplete: [user input]
```

**Inputs**:
- `task_id`: Required integer, must correspond to existing task

**Success Output** (toggle to complete):
```
Success: Task {id} marked as complete.
```

**Success Output** (toggle to incomplete):
```
Success: Task {id} marked as incomplete.
```

**Error Cases**:
| Error Condition | Error Message |
|----------------|---------------|
| task_id is not a number | `Error: Invalid ID format. Please enter a number.` |
| task_id not found | `Error: Task ID {id} not found.` |

**Postconditions**:
- Task completed status toggled (False → True or True → False)
- Task ID, title, description unchanged
- Returns to main menu

**Example Session**:
```
Enter task ID to mark as complete/incomplete: 1
Success: Task 1 marked as complete.
```

---

### 6. Exit

**Menu Selection**: Option 6

**Prompts**: None

**Inputs**: None

**Output**:
```
Thank you for using Todo List! Goodbye.
```

**Postconditions**:
- Application terminates
- All tasks lost (in-memory only, no persistence)
- Session ends

**Example Session**:
```
Enter your choice (1-6): 6
Thank you for using Todo List! Goodbye.
```

## Error Handling Protocol

### Input Validation

**Non-Numeric Input for Menu**:
```
Enter your choice (1-6): abc
Error: Invalid option. Please try again.

=== Todo List Menu ===
...
```

**Non-Numeric Input for Task ID**:
```
Enter task ID to update: abc
Error: Invalid ID format. Please enter a number.
```

**Out of Range Menu Option**:
```
Enter your choice (1-6): 9
Error: Invalid option. Please try again.
```

**Task Not Found**:
```
Enter task ID to delete: 99
Error: Task ID 99 not found.
```

**Empty Title**:
```
Enter task title:
Error: Title cannot be empty.
```

### Error Handling Principles

1. **Never Crash**: All invalid inputs caught and handled gracefully per FR-012
2. **Specific Messages**: Error messages include context (e.g., which ID not found) per FR-009
3. **User-Friendly**: Plain language, no stack traces or technical jargon
4. **Retry Allowed**: After error, user returns to menu or can retry operation
5. **No Silent Failures**: All errors explicitly communicated to user

## Display Formatting

### Status Indicators

| State | Display |
|-------|---------|
| Incomplete | `[ ]` |
| Complete | `[x]` |

### Task List Format

```
ID: {id} | {status} {title}
Description: {description}
```

- Consistent spacing and alignment
- Blank line between tasks for readability
- Description shown even if empty
- Fits in typical 80-character terminal width for reasonable task lengths

### Menu Borders

- Top/bottom borders: `===` or `===` (equal signs)
- Consistent width across all menus
- Clear visual separation from operation output

## Session Flow

```
┌─────────────────────────────────────────────────────┐
│ Application Start                                   │
│ (No welcome message, direct to menu)                │
└────────────────┬────────────────────────────────────┘
                 │
                 ▼
         ┌───────────────────┐
         │  Display Main Menu│
         └────────┬──────────┘
                  │
                  ▼
         ┌───────────────────┐
         │ User Selects Option│
         └────────┬──────────┘
                  │
        ┌─────────┼─────────┬─────────┬─────────┬─────────┐
        │         │         │         │         │         │
        ▼         ▼         ▼         ▼         ▼         ▼
    ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐
    │ Add  │ │ View │ │Update│ │Delete│ │Toggle│ │ Exit │
    │ Task │ │Tasks │ │ Task │ │ Task │ │ Task │ │      │
    └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘
        │        │        │        │        │        │
        └────────┴────────┴────────┴────────┴────────┤
                                                      │
        ┌─────────────────────────────────────────────┘
        │
        ▼
    Loop back to Main Menu     Exit: Application Ends
```

## Non-Functional Requirements

### Performance

- All operations respond in under 1 second for typical usage (< 100 tasks)
- No perceptible lag when displaying task list (< 100 tasks)

### Usability

- Clear prompts for all inputs per NFR-005
- Consistent terminology across all operations
- Minimal typing required (numbered menu, short confirmations)
- First-time users can complete workflow in under 2 minutes per SC-001

### Compatibility

- Works on any terminal supporting standard ASCII characters
- Cross-platform: Windows, Linux, macOS
- No special terminal features required (no colors, cursor control, etc.)
- Minimum 80-character terminal width recommended for readability

## Examples: Complete Sessions

### Example 1: Basic Workflow

```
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
Enter your choice (1-6): 2

=== Your Tasks ===

ID: 1 | [ ] Buy groceries
Description: Milk, eggs, bread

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
Enter your choice (1-6): 6

Thank you for using Todo List! Goodbye.
```

### Example 2: Error Handling

```
Enter your choice (1-6): abc
Error: Invalid option. Please try again.

=== Todo List Menu ===
...

Enter your choice (1-6): 3

Enter task ID to update: xyz
Error: Invalid ID format. Please enter a number.

=== Todo List Menu ===
...

Enter your choice (1-6): 4

Enter task ID to delete: 99
Error: Task ID 99 not found.

=== Todo List Menu ===
...
```

## Contract Compliance

This CLI interface contract satisfies all functional requirements from the specification:

- **FR-001**: Add task with required title, optional description ✅
- **FR-002**: Auto-assign unique ID ✅ (shown in success messages)
- **FR-003**: Display tasks with ID, title, description, status indicator ✅
- **FR-004**: Update task title/description by ID ✅
- **FR-005**: Delete task by ID ✅
- **FR-006**: Toggle completion status by ID ✅
- **FR-007**: Validate inputs, clear error messages ✅
- **FR-008**: Menu-driven interface with numbered options ✅
- **FR-009**: Specific error messages for invalid IDs ✅
- **FR-010**: In-memory storage (implied, no save/load operations) ✅
- **FR-011**: Exit command ✅
- **FR-012**: Never crash, graceful error handling ✅

## References

- Spec: `specs/001-console-todo-app/spec.md` (functional requirements, acceptance scenarios)
- Data Model: `specs/001-console-todo-app/data-model.md` (Task entity, validation rules)
- Research: `specs/001-console-todo-app/research.md` (CLI design decisions)
