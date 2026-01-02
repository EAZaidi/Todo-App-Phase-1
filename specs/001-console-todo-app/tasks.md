---

description: "Task list for Console Todo Application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/cli-interface.md

**Tests**: No automated testing framework in Phase I per spec Out of Scope section

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, no `tests/` at repository root (Phase I has no tests)
- Paths shown below use single project structure from plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create src/ directory structure (src/, src/models/)
- [x] T002 [P] Create README.md with project description, Python 3.13+ requirement, and UV setup instructions
- [x] T003 [P] Create pyproject.toml for UV package management with project metadata

**Checkpoint**: Basic project structure created, ready for foundational components

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 [P] [US1] Create Task dataclass in src/models/task.py with fields: id (int), title (str), description (str), completed (bool=False)
- [x] T005 [US1] Create TodoManager class in src/todo_manager.py with __init__ method initializing empty task list and ID counter
- [x] T006 [P] [US1] Implement add_task method in src/todo_manager.py: validate title non-empty, assign auto-increment ID, append to list, return Task
- [x] T007 [P] [US1] Implement get_all_tasks method in src/todo_manager.py: return list of all tasks
- [x] T008 [P] Create main.py in src/ with main() function and basic CLI loop structure (while True with menu display)

**Checkpoint**: Foundation ready - Task model, TodoManager with add/view methods, main loop structure complete

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with title/description and view all tasks with IDs and status indicators

**Independent Test**: Launch app, add 3 tasks (vary title/description), view list to verify all appear with IDs 1-3, status `[ ]`, then exit

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement display_menu function in src/main.py: print menu with options 1-6 (Add, View, Update, Delete, Toggle, Exit)
- [x] T010 [P] [US1] Implement get_menu_choice function in src/main.py: get user input, validate 1-6, handle ValueError for non-numeric, return int or None
- [x] T011 [US1] Implement handle_add_task function in src/main.py: prompt for title/description, call manager.add_task, display success with ID, handle ValueError for empty title
- [x] T012 [US1] Implement handle_view_tasks function in src/main.py: call manager.get_all_tasks, format and print each task with "ID: X | [status] title" and "Description: Y", handle empty list with "No tasks found"
- [x] T013 [US1] Wire menu options 1 and 2 in main loop in src/main.py: call handle_add_task for option 1, handle_view_tasks for option 2
- [x] T014 [US1] Implement exit functionality for option 6 in src/main.py: print goodbye message and break loop

**Checkpoint**: User Story 1 complete - users can add tasks and view task list. MVP is functional.

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Users can toggle task completion status to track progress

**Independent Test**: Create 2 tasks, mark task 1 complete (verify `[x]`), view list, toggle task 1 back to incomplete (verify `[ ]`), verify task 2 still `[ ]`

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement get_task_by_id method in src/todo_manager.py: linear search for task with matching ID, return Task or None
- [x] T016 [US2] Implement toggle_complete method in src/todo_manager.py: find task by ID, toggle completed field (not completed), return True if found else False
- [x] T017 [US2] Implement handle_toggle_complete function in src/main.py: prompt for task ID, validate integer input, call manager.toggle_complete, display success/error messages
- [x] T018 [US2] Update handle_view_tasks in src/main.py to display status indicator: "[x]" if task.completed else "[ ]"
- [x] T019 [US2] Wire menu option 5 in main loop in src/main.py: call handle_toggle_complete for option 5

**Checkpoint**: User Story 2 complete - users can mark tasks complete/incomplete independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Users can modify task title or description to correct mistakes

**Independent Test**: Create task "Old title" with "Old desc", update to "New title" keeping description, verify change, update description to "New desc" keeping title, verify change

### Implementation for User Story 3

- [x] T020 [US3] Implement update_task method in src/todo_manager.py: find task by ID, update title if provided and non-empty, update description if provided, return True if found else False
- [x] T021 [US3] Implement handle_update_task function in src/main.py: prompt for task ID, get current task, prompt for new title (show current, allow Enter to keep), prompt for new description (show current, allow Enter to keep), validate title non-empty if changing, call manager.update_task, display success/error
- [x] T022 [US3] Wire menu option 3 in main loop in src/main.py: call handle_update_task for option 3

**Checkpoint**: User Story 3 complete - users can update task details independently

---

## Phase 6: User Story 4 - Delete Unwanted Tasks (Priority: P4)

**Goal**: Users can remove tasks no longer needed

**Independent Test**: Create 3 tasks, delete task 2 with confirmation, view list to verify only tasks 1 and 3 remain, attempt delete task 99 to verify error message

### Implementation for User Story 4

- [x] T023 [US4] Implement delete_task method in src/todo_manager.py: find task by ID, remove from list if found, return True if deleted else False
- [x] T024 [US4] Implement handle_delete_task function in src/main.py: prompt for task ID, validate integer, prompt for confirmation (yes/no), call manager.delete_task if confirmed, display success/cancelled/error messages
- [x] T025 [US4] Wire menu option 4 in main loop in src/main.py: call handle_delete_task for option 4

**Checkpoint**: User Story 4 complete - users can delete tasks independently

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final touches

- [x] T026 [P] Add type hints to all functions in src/main.py if not already present
- [x] T027 [P] Add type hints to all methods in src/todo_manager.py if not already present
- [x] T028 [P] Add docstrings to Task dataclass and key functions in src/models/task.py
- [x] T029 [P] Verify PEP 8 compliance across all files (run black formatter if available)
- [x] T030 Review error messages for consistency and clarity across all handle_* functions in src/main.py
- [x] T031 Test complete workflow per quickstart.md: add 3 tasks, mark 1 complete, update 1, delete 1, verify final state
- [x] T032 Verify all edge cases from spec.md: non-numeric ID input, invalid menu option, empty title, very long title/description, ID gaps after deletion

**Checkpoint**: All polish tasks complete, application ready for Phase I validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Depends on Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Depends on Foundational (Phase 2) - Uses get_task_by_id, builds on view functionality from US1
- **User Story 3 (P3)**: Depends on Foundational (Phase 2) - Uses get_task_by_id, independent of US2
- **User Story 4 (P4)**: Depends on Foundational (Phase 2) - Uses get_task_by_id, independent of US2 and US3

**Note**: User Stories 2, 3, and 4 all use get_task_by_id helper (implemented in US2). To maximize parallelism, implement T015 (get_task_by_id) first in Phase 4, then US3 and US4 can proceed in parallel with US2.

### Within Each Phase

**Phase 2 (Foundational)**:
- T004 (Task dataclass) can run in parallel with T005 (TodoManager init) and T008 (main.py structure)
- T006, T007 depend on T005 (need TodoManager class)
- All can run in parallel once dependencies satisfied

**Phase 3 (User Story 1)**:
- T009, T010 can run in parallel (different functions in main.py)
- T011, T012 can run in parallel after T009, T010 (use display_menu, get_menu_choice)
- T013, T014 depend on T011, T012 (wire handlers into main loop)

**Phase 4 (User Story 2)**:
- T015, T016 can run in parallel in todo_manager.py
- T017 depends on T016 (calls toggle_complete)
- T018 can run in parallel with T017 (different part of main.py)
- T019 depends on T017 (wires handler)

**Phase 5 (User Story 3)**:
- T020 can run in parallel with T021 if T015 (get_task_by_id) is already implemented
- T022 depends on T021

**Phase 6 (User Story 4)**:
- T023 can run in parallel with T024 if T015 (get_task_by_id) is already implemented
- T025 depends on T024

**Phase 7 (Polish)**:
- T026, T027, T028, T029 can all run in parallel (different files or independent concerns)
- T030, T031, T032 are review/testing tasks, can run after code changes

---

## Parallel Opportunities

### Foundational Phase (Phase 2)

```bash
# Launch in parallel:
Task T004: "Create Task dataclass in src/models/task.py"
Task T005: "Create TodoManager class in src/todo_manager.py"
Task T008: "Create main.py with main loop structure"

# Then launch in parallel:
Task T006: "Implement add_task method"
Task T007: "Implement get_all_tasks method"
```

### User Story 1 (Phase 3)

```bash
# Launch in parallel:
Task T009: "Implement display_menu function in src/main.py"
Task T010: "Implement get_menu_choice function in src/main.py"

# Then launch in parallel:
Task T011: "Implement handle_add_task function"
Task T012: "Implement handle_view_tasks function"
```

### User Story 2 (Phase 4)

```bash
# Launch in parallel:
Task T015: "Implement get_task_by_id method"
Task T016: "Implement toggle_complete method"

# Then launch in parallel:
Task T017: "Implement handle_toggle_complete function"
Task T018: "Update handle_view_tasks for status indicator"
```

### Cross-Story Parallelism

After Phase 2 (Foundational) completes and T015 (get_task_by_id) is implemented:

```bash
# Can launch User Stories 2, 3, 4 in parallel (different team members):
User Story 2 tasks: T016, T017, T018, T019
User Story 3 tasks: T020, T021, T022
User Story 4 tasks: T023, T024, T025
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T008) - CRITICAL blocking phase
3. Complete Phase 3: User Story 1 (T009-T014)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Launch app: `python src/main.py`
   - Add 3 tasks with varying titles/descriptions
   - View task list - verify all 3 appear with IDs, titles, descriptions, status `[ ]`
   - Attempt add task with empty title - verify error
   - Exit app
5. If validation passes, User Story 1 (MVP) is complete and functional

### Incremental Delivery

1. Complete Setup + Foundational (Phase 1-2) → Foundation ready
2. Add User Story 1 (Phase 3) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (Phase 4) → Test independently (mark tasks complete/incomplete) → Deploy/Demo
4. Add User Story 3 (Phase 5) → Test independently (update task details) → Deploy/Demo
5. Add User Story 4 (Phase 6) → Test independently (delete tasks) → Deploy/Demo
6. Polish (Phase 7) → Final validation per quickstart.md
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers or sequential Claude Code sessions:

1. Team completes Setup + Foundational together (Phase 1-2)
2. Implement T015 (get_task_by_id helper) first
3. Once T015 done, launch in parallel:
   - Developer/Session A: User Story 2 (T016-T019)
   - Developer/Session B: User Story 3 (T020-T022)
   - Developer/Session C: User Story 4 (T023-T025)
4. Stories complete and integrate independently
5. Run Phase 7 polish after all stories done

---

## Notes

- **[P] tasks**: Different files or independent functions, no dependencies on incomplete tasks
- **[Story] label**: Maps task to specific user story for traceability (US1, US2, US3, US4)
- **Each user story should be independently completable and testable**
- **No tests directory**: Phase I has no automated testing per spec Out of Scope
- **Type hints**: Add during implementation or in polish phase (T026-T027)
- **Commit strategy**: Commit after each task or logical group (e.g., all US1 tasks)
- **Stop at any checkpoint**: Validate story independently before proceeding
- **Avoid**: Vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Count Summary

- **Total Tasks**: 32
- **Setup (Phase 1)**: 3 tasks
- **Foundational (Phase 2)**: 5 tasks (BLOCKING)
- **User Story 1 (Phase 3)**: 6 tasks (MVP)
- **User Story 2 (Phase 4)**: 5 tasks
- **User Story 3 (Phase 5)**: 3 tasks
- **User Story 4 (Phase 6)**: 3 tasks
- **Polish (Phase 7)**: 7 tasks

**Parallel Opportunities**: 17 tasks marked [P] for potential parallel execution

**MVP Scope**: Phases 1-3 (14 tasks) deliver complete Create and View functionality

---

## Validation Checklist

After completing all tasks, verify:

- [ ] All 32 tasks marked as complete
- [ ] All files exist at specified paths (src/main.py, src/todo_manager.py, src/models/task.py)
- [ ] Application runs: `python src/main.py` displays menu
- [ ] User Story 1 works: Add task, view tasks
- [ ] User Story 2 works: Mark task complete/incomplete, status indicator updates
- [ ] User Story 3 works: Update task title/description
- [ ] User Story 4 works: Delete task with confirmation
- [ ] All edge cases handled: invalid input, empty title, non-existent ID
- [ ] No crashes on any user input (per FR-012)
- [ ] PEP 8 compliance, type hints on all functions
- [ ] Complete workflow per quickstart.md succeeds
- [ ] Constitution compliance: code generated by Claude Code, in-memory only, CLI only, Python 3.13+, stdlib only
