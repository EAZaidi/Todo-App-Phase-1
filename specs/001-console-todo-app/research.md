# Research: Console Todo Application

**Feature**: Console Todo Application
**Branch**: 001-console-todo-app
**Date**: 2025-12-31
**Purpose**: Document technical decisions, best practices, and architectural patterns for Phase I implementation

## Overview

This research phase documents all technical decisions for building an in-memory Python console todo application. Since the project constitution strictly defines technical constraints (Python 3.13+, standard library only, in-memory storage, CLI only), this research focuses on best practices within those constraints and documents the rationale for architectural choices.

## Technical Decisions

### 1. Data Structure for Task Storage

**Decision**: Use Python list to store Task objects in TodoManager class

**Rationale**:
- Simple and efficient for small-scale usage (10-100 tasks typical per spec)
- Preserves insertion order (tasks displayed in creation order)
- Supports all required operations: add (append), view (iterate), update (index access), delete (remove), find by ID (linear search)
- No need for complex indexing since scale is small (<100 tasks expected)
- Standard library only - no external dependencies

**Alternatives Considered**:
- **Dictionary (id → Task)**: More efficient O(1) lookup by ID, but adds complexity for iteration order. Rejected because linear search O(n) is acceptable for <100 tasks, and list preserves natural order.
- **OrderedDict**: Combines dict lookup with order preservation, but unnecessary overhead for small scale. Rejected due to added complexity for minimal benefit.
- **Custom data structure**: Over-engineering for Phase I. Rejected per constitution's simplicity principle.

**Implementation**:
```python
class TodoManager:
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id: int = 1
```

### 2. Task ID Generation Strategy

**Decision**: Auto-incrementing integer starting from 1, no ID reuse after deletion

**Rationale**:
- Simple and predictable for users (IDs increment sequentially: 1, 2, 3, ...)
- Aligns with spec assumption: "Tasks are identified by integer IDs starting from 1 and incrementing"
- No collision risk with simple counter increment
- ID gaps after deletion are acceptable per spec: "Task IDs are not reused after deletion (gaps in ID sequence are acceptable)"
- Matches constitutional requirement for auto-incrementing or UUID IDs (chose simpler option)

**Alternatives Considered**:
- **UUID**: Globally unique, but overly complex for single-user in-memory app. Rejected for being unnecessarily complicated.
- **ID reuse**: Reuse IDs of deleted tasks to fill gaps. Rejected because spec explicitly accepts gaps and reuse could confuse users.
- **Zero-based indexing**: Start from 0 instead of 1. Rejected because spec examples use human-friendly 1-based IDs.

**Implementation**:
```python
def add_task(self, title: str, description: str = "") -> Task:
    task = Task(id=self._next_id, title=title, description=description, completed=False)
    self._next_id += 1
    self._tasks.append(task)
    return task
```

### 3. Task Model Design

**Decision**: Use Python dataclass with frozen=False for mutable fields

**Rationale**:
- Dataclass provides clean syntax, type hints, and automatic __init__, __repr__, __eq__
- Fields: id (int, immutable in practice), title (str, mutable), description (str, mutable), completed (bool, mutable)
- Not frozen because title, description, and completed need to be mutable for update operations
- ID immutability enforced by convention (not exposed in update operations), not language feature
- Aligns with constitutional requirement: "Use a Task dataclass or simple class"

**Alternatives Considered**:
- **NamedTuple**: Immutable, would require creating new Task objects for updates. Rejected because spec requires in-place updates.
- **Regular class**: More verbose, loses dataclass benefits. Rejected for unnecessary boilerplate.
- **Frozen dataclass with copy-on-update**: Functional approach but adds complexity. Rejected for simplicity.

**Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool = False
```

### 4. CLI Menu Structure

**Decision**: Numbered menu with 6 options (5 features + exit)

**Rationale**:
- Matches constitutional recommendation: "Menu-driven numbered options (1-6 for 5 features + exit)"
- Clear and intuitive for users per FR-008
- Simple input validation (check if input is 1-6)
- Aligns with spec success criteria SC-001: workflow completion under 2 minutes

**Menu Options**:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task as Complete
6. Exit

**Alternatives Considered**:
- **Command-line arguments**: e.g., `todo add "title"`. Rejected because spec emphasizes interactive menu-driven interface.
- **Text commands**: e.g., type "add", "view", "exit". Rejected for being less intuitive than numbers for menu selection.
- **Single-letter shortcuts**: e.g., "a" for add, "v" for view. Rejected for potential confusion and less clarity than numbered menu.

**Implementation Pattern**:
```python
def display_menu():
    print("\n=== Todo List Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete")
    print("6. Exit")
    print("=" * 22)
```

### 5. Input Validation Strategy

**Decision**: Validate all inputs with try-except blocks and clear error messages

**Rationale**:
- Constitutional requirement: "Graceful error handling (e.g., invalid ID, empty input)"
- Spec requirement FR-007: "System MUST validate all user inputs and display clear error messages"
- Spec requirement FR-012: "System MUST never crash on user input"
- Success criteria SC-003: "100% of invalid inputs result in clear error messages rather than crashes"

**Validation Points**:
- Menu option: Check if input is integer 1-6, handle ValueError for non-numeric input
- Task ID: Check if input is integer, verify task exists, provide specific error "Task ID X not found"
- Title: Check if non-empty string, reject empty titles per FR-001
- Description: Allow empty strings (optional per FR-001)

**Error Message Format**:
- Specific and actionable: "Task ID 99 not found" not just "Error"
- User-friendly: "Invalid ID format. Please enter a number." not "ValueError: invalid literal"
- No stack traces exposed to user

**Implementation Pattern**:
```python
try:
    task_id = int(input("Enter task ID: "))
except ValueError:
    print("Error: Invalid ID format. Please enter a number.")
    return

task = manager.get_task_by_id(task_id)
if task is None:
    print(f"Error: Task ID {task_id} not found.")
    return
```

### 6. Status Indicator Display

**Decision**: Use `[ ]` for incomplete, `[x]` for complete

**Rationale**:
- Explicitly specified in spec FR-003 and multiple acceptance scenarios
- Standard checkbox convention recognizable to users
- ASCII characters compatible with all terminals
- Simple to render with f-string: `"[x]" if task.completed else "[ ]"`

**Display Format**:
```
ID: 1 | [x] Buy groceries
Description: Milk, eggs, bread

ID: 2 | [ ] Call dentist
Description: Schedule appointment
```

**Alternatives Considered**:
- **✓/✗ symbols**: Unicode checkmarks. Rejected due to potential terminal compatibility issues.
- **DONE/TODO text**: Longer, less scannable. Rejected for verbosity.
- **Colored output**: Green for complete, default for incomplete. Rejected because spec doesn't require color and adds dependency on terminal capabilities.

### 7. Code Organization and Modularity

**Decision**: Three-file structure with clear separation of concerns

**Rationale**:
- Constitutional requirement: "Separate CLI interface from business logic"
- Constitutional requirement: "Keep functions small (< 20 lines ideal, < 50 maximum)"
- Single responsibility principle for each module

**File Organization**:

**src/models/task.py**:
- Task dataclass definition only
- No business logic, pure data model
- ~15 lines total

**src/todo_manager.py**:
- TodoManager class with CRUD methods
- Methods: add_task, get_all_tasks, get_task_by_id, update_task, delete_task, toggle_complete
- Each method < 20 lines, single responsibility
- No CLI interaction, returns data or None
- ~100-120 lines total

**src/main.py**:
- CLI loop and menu display
- Input handling and validation
- Calls TodoManager methods
- Displays results to user
- ~150-200 lines total (includes menu display, input prompts, error handling for each operation)

**Rationale for Separation**:
- Task model can be tested/understood independently
- TodoManager is pure business logic, no I/O coupling
- main.py handles all user interaction, making CLI changes easy
- Each file has clear, single purpose

### 8. Error Handling Philosophy

**Decision**: Fail gracefully with informative messages, never crash

**Rationale**:
- Constitutional requirement: error handling must be graceful
- Spec FR-012: "System MUST never crash on user input"
- Spec SC-003: "100% of invalid inputs result in clear error messages"

**Strategy**:
- Use try-except for input conversion (int, string processing)
- Check preconditions (task exists, title not empty) before operations
- Return None or False for failed operations in TodoManager
- Display user-friendly error messages in main.py
- No bare except clauses (constitutional prohibition)
- No silent failures (always inform user of errors)

**Error Categories**:
1. **Input Format Errors**: Non-numeric ID, invalid menu option → "Invalid format. Please enter a number."
2. **Not Found Errors**: Task ID doesn't exist → "Task ID X not found."
3. **Validation Errors**: Empty title → "Error: Title cannot be empty."
4. **General Errors**: Unexpected issues → "Error: [specific description]."

### 9. Performance Considerations

**Decision**: Linear search acceptable for task operations

**Rationale**:
- Spec SC-005: "Handle 100 tasks without performance degradation"
- Linear search O(n) acceptable for n ≤ 100
- Typical usage 10-100 tasks per spec assumptions
- Optimization premature for this scale
- Simplicity over performance aligns with constitutional "simplicity" principle

**Operations Performance**:
- Add task: O(1) - append to list
- View all tasks: O(n) - iterate list
- Find by ID: O(n) - linear search (acceptable for n ≤ 100)
- Update task: O(n) - find + update
- Delete task: O(n) - find + remove
- Toggle complete: O(n) - find + update field

**When to Optimize**: If future phases scale to 1000+ tasks, consider dict-based indexing. Not needed for Phase I.

### 10. Type Hints and Static Analysis

**Decision**: Full type hints on all function signatures, fields, and return types

**Rationale**:
- Constitutional requirement: "Type hints on all function signatures"
- Constitutional requirement: "Descriptive variable and function names"
- Enables static type checking with mypy (optional but valuable)
- Self-documenting code
- Aligns with Python 3.13+ modern best practices

**Type Hint Coverage**:
- All function parameters: `def add_task(self, title: str, description: str = "") -> Task:`
- All return types: `-> Task`, `-> list[Task]`, `-> Task | None`
- All class fields in dataclass: `id: int`, `title: str`, `completed: bool`
- TodoManager internal fields: `self._tasks: list[Task]`, `self._next_id: int`

**Benefits**:
- Catch type errors before runtime
- IDE autocomplete and inline documentation
- Clearer contracts between functions
- Easier to understand code intent

## Best Practices Applied

### PEP 8 Style Guide

- 4-space indentation
- Max line length 88 characters (Black formatter default, more permissive than strict 79)
- Snake_case for functions and variables
- PascalCase for classes (Task, TodoManager)
- Two blank lines between top-level definitions
- Docstrings for all public functions (though minimal given simplicity)

### Function Design

- Single responsibility per function
- Max ~20 lines per function (aim), hard limit 50 lines (constitution)
- Descriptive names: `add_task`, `get_task_by_id`, `toggle_complete` not `add`, `get`, `toggle`
- Clear parameters: `title: str, description: str` not `t: str, d: str`
- Explicit return types

### Error Messages

- Specific and actionable
- Include context (e.g., which ID not found)
- User-friendly language (no technical jargon or stack traces)
- Consistent format across all operations

### Code Comments

- Only where logic is non-obvious (constitutional requirement: "Code comments only where logic is non-obvious")
- For this simple app, most code should be self-documenting via clear names and type hints
- Comments for rationale, not "what" (code shows what)

## Open Questions (None)

All technical decisions are fully specified by the constitution and spec. No open questions or NEEDS CLARIFICATION items remain.

## Dependencies and Tools

### Runtime Dependencies

- Python 3.13 or higher (only dependency)
- No external libraries

### Development Dependencies

- **UV**: Package/environment manager (constitutional requirement for package management)
- **Black** (optional): Code formatter for PEP 8 compliance
- **Ruff** (optional): Fast Python linter for style checking
- **mypy** (optional): Static type checker for type hint validation

**Note**: Development dependencies are allowed per constitution exceptions: "UV for package management (development only), Pytest for testing (development only, if testing is added), Black/Ruff for formatting (development only)"

## Next Steps

With all technical decisions documented and no open questions:

1. ✅ Research complete - all decisions made and documented
2. ⏭️ Proceed to Phase 1: Generate data-model.md (Task entity specification)
3. ⏭️ Proceed to Phase 1: Generate contracts/ (CLI interaction contract)
4. ⏭️ Proceed to Phase 1: Generate quickstart.md (setup and usage guide)
5. ⏭️ Re-evaluate Constitution Check post-design
6. ⏭️ Ready for Phase 2: Generate tasks.md via `/sp.tasks` command

## References

- Constitution: `.specify/memory/constitution.md` (v1.0.0)
- Spec: `specs/001-console-todo-app/spec.md`
- Plan: `specs/001-console-todo-app/plan.md`
- Python 3.13 Documentation: https://docs.python.org/3.13/
- PEP 8 Style Guide: https://peps.python.org/pep-0008/
- Python Dataclasses: https://docs.python.org/3/library/dataclasses.html
