# The Evolution of Todo - Phase I Constitution

<!--
Sync Impact Report:
Version Change: Initial → 1.0.0
Rationale: First formal constitution for Phase I. MAJOR version (1.0.0) because this establishes the foundational governance for the project.

Modified Principles: N/A (new constitution)
Added Sections:
  - Core Development Principles (Zero Manual Human Coding, Spec-Driven Development, Agentic Workflow, Clean Code)
  - Strict Technical Constraints (Language, Storage, Interaction, Dependencies, Structure, Package Management)
  - Phase I Feature Scope (5 locked features)
  - Architectural Guidelines (Architecture, IDs, Error Handling, CLI, Status Display)
  - Enforcement & Compliance (Spec adherence, Prompt validation, Review gates)
  - Governance (Amendment process, versioning, compliance review)

Removed Sections: N/A (new constitution)

Templates Requiring Updates:
  ✅ .specify/templates/spec-template.md - Reviewed, aligns with constitution requirements
  ✅ .specify/templates/plan-template.md - Reviewed, Constitution Check section present
  ✅ .specify/templates/tasks-template.md - Reviewed, aligns with spec-driven workflow
  ✅ .specify/templates/phr-template.prompt.md - Not reviewed (recording template, doesn't need alignment)
  ⚠  .specify/templates/adr-template.md - Not reviewed (decision template, should align but lower priority)
  ⚠  .specify/templates/checklist-template.md - Not reviewed (checklist template, should align but lower priority)
  ⚠  .specify/templates/agent-file-template.md - Not reviewed (agent template, should verify alignment)

Follow-up TODOs: None (all placeholders filled)

Date: 2025-12-31
-->

## Core Development Principles

### I. Zero Manual Human Coding (NON-NEGOTIABLE)

No human may write, edit, or commit production code directly. All code in `/src` MUST be generated exclusively by Claude Code based on approved tasks derived from specifications.

**Rationale**: Enforces spec-driven development discipline, ensures full traceability from requirement to implementation, and validates that AI can autonomously generate production-ready code.

**Enforcement**:
- All code commits must reference the task ID and spec version
- Manual code edits in `/src` invalidate the phase
- Reviews verify AI-only generation via commit metadata

### II. Spec-Driven Development (NON-NEGOTIABLE)

Specifications are the single source of truth. Code exists only to fulfill the spec. Changes require spec updates first.

**Rationale**: Prevents scope creep, maintains clear requirements documentation, and ensures all stakeholders agree on functionality before implementation.

**Workflow**:
1. Write/refine spec in `specs/<feature>/spec.md`
2. Generate plan in `specs/<feature>/plan.md`
3. Break into tasks in `specs/<feature>/tasks.md`
4. Implement each task via Claude Code
5. Review output against spec
6. Iterate spec if needed and restart cycle

### III. Agentic Workflow Enforcement (NON-NEGOTIABLE)

All implementation work MUST follow the defined agentic workflow with full documentation of prompts, outputs, and iterations in `CLAUDE.md` and specs history.

**Required Steps**:
1. Specification → Planning → Task Breakdown → Implementation → Review
2. Each step must be documented with inputs, outputs, and AI interactions
3. Prompt History Records (PHRs) capture all AI exchanges
4. Iterations require justification and spec amendment

**Rationale**: Validates reproducibility of AI-driven development, enables learning from AI interactions, and maintains audit trail for decisions.

### IV. Clean Code Mandatory (NON-NEGOTIABLE)

Generated code MUST be readable, modular, follow PEP 8, use type hints, and employ simple, well-named functions and classes.

**Standards**:
- PEP 8 compliance enforced
- Type hints on all function signatures
- Descriptive variable and function names
- Functions limited to single responsibility
- Maximum cyclomatic complexity: 10
- Code comments only where logic is non-obvious

**Rationale**: Ensures AI-generated code meets professional standards, facilitates maintainability, and demonstrates AI capability to produce quality code.

## Strict Technical Constraints

### Language & Version

**MUST**: Python 3.13 or higher only
**MUST NOT**: Use any other language or Python version below 3.13

**Rationale**: Ensures consistent modern Python features, type system capabilities, and performance characteristics.

### Storage

**MUST**: Use in-memory only (list/dict of task objects)
**MUST NOT**: Use files, databases, or any form of persistence

**Rationale**: Simplifies Phase I to focus on core logic and AI code generation without infrastructure complexity.

**Permitted Patterns**:
- Lists containing task dictionaries or dataclass instances
- Dictionaries mapping task IDs to task objects
- Module-level variables for storage (reset on restart)

### Interaction

**MUST**: Command-line interface (CLI) only with console-based input/output
**MUST NOT**: GUI, web interfaces, REST APIs, or frameworks

**Rationale**: Minimal surface area for Phase I validation of core functionality and AI generation capabilities.

**Permitted Patterns**:
- `input()` for user input
- `print()` for output
- Menu-driven text interfaces
- Simple command parsers

### Dependencies

**MUST**: Use only Python standard library
**MUST NOT**: Install or use external libraries (except development tools)

**Exceptions**:
- UV for package management (development only)
- Pytest for testing (development only, if testing is added)
- Black/Ruff for formatting (development only)

**Rationale**: Eliminates dependency management complexity, ensures portability, and validates core Python capabilities.

### Project Structure

**MUST** follow this structure:

```
/
├── src/                  # All generated Python source code
│   ├── main.py          # Entry point and CLI loop
│   ├── todo_manager.py  # Task management logic
│   └── models/          # Data models (Task class/dataclass)
├── specs/               # Feature specifications
├── history/            # PHRs and ADRs
├── .specify/           # Templates and scripts
├── CLAUDE.md           # Complete AI interaction record
└── README.md           # Setup and run instructions
```

**MUST NOT**:
- Create files outside this structure
- Store code outside `/src`
- Mix documentation with code

**Rationale**: Clear separation of concerns, predictable layout, and easy navigation.

### Package Management

**MUST**: Use UV for virtual environment and dependency management
**MUST**: Document all UV commands in README.md

**Rationale**: Modern Python tooling, reproducible environments, and fast dependency resolution.

## Phase I Feature Scope (LOCKED - No Additions)

Only the following five core features are permitted. No additional features may be added in Phase I.

### 1. Add Task

**MUST**:
- Accept required title (non-empty string)
- Accept optional description (string)
- Auto-assign unique ID (integer or UUID)
- Store task in-memory

**MUST NOT**:
- Require due dates, priorities, tags, or other metadata

### 2. View Task List

**MUST**:
- Display all tasks with ID, title, description, and completion status
- Show completion indicator: `[ ]` incomplete, `[x]` complete
- Format for readability

**MUST NOT**:
- Implement filtering, sorting, searching, or pagination

### 3. Update Task

**MUST**:
- Modify title or description of existing task by ID
- Handle invalid IDs gracefully with error message

**MUST NOT**:
- Allow updating completion status (use Mark as Complete)
- Update multiple tasks at once

### 4. Delete Task

**MUST**:
- Remove task by ID
- Handle invalid IDs gracefully with error message
- Confirm deletion or warn user

**MUST NOT**:
- Implement undo/redo
- Delete multiple tasks at once

### 5. Mark as Complete

**MUST**:
- Toggle completion status of task by ID
- Update status indicator in task list
- Handle invalid IDs gracefully

**MUST NOT**:
- Add partial completion or progress tracking
- Require completion notes or timestamps

**Scope Lock Rationale**: Phase I validates core AI generation capabilities. Additional features dilute focus, complicate testing, and delay validation. Future phases can build incrementally.

## Architectural Guidelines

### Architecture

**MUST**:
- Use a `Task` dataclass or simple class for task representation
- Implement a manager class or module for CRUD operations
- Separate CLI interface from business logic
- Keep functions small (< 20 lines ideal, < 50 maximum)

**RECOMMENDED Patterns**:
- `Task` dataclass with id, title, description, completed fields
- `TodoManager` class with add, list, update, delete, mark_complete methods
- `main.py` for CLI loop and menu
- Simple input validation functions

**Rationale**: Testable components, clear separation of concerns, and maintainable structure.

### Unique IDs

**MUST**: Implement auto-incrementing integer or UUID-based IDs
**MUST**: Ensure ID uniqueness across all tasks
**MUST**: Handle ID gaps gracefully (after deletion)

**Rationale**: Critical for task identification and demonstrates proper data modeling.

### Error Handling

**MUST**:
- Validate all user inputs
- Provide clear error messages for invalid operations
- Handle invalid IDs with specific messages (e.g., "Task ID 5 not found")
- Never crash on user input

**MUST NOT**:
- Use bare `except:` clauses
- Suppress errors silently

**Rationale**: Professional-grade error handling validates AI capability to generate robust code.

### CLI Design

**MUST**:
- Provide intuitive menu or command system
- Display clear prompts and instructions
- Support exit/quit command

**RECOMMENDED**:
- Menu-driven numbered options (1-6 for 5 features + exit)
- Clear headings and separators for readability
- Confirmation prompts for destructive operations

**Rationale**: User experience matters even for validation projects; demonstrates AI understanding of UX.

### Status Display

**MUST**:
- Clearly indicate completion status in list view
- Use consistent formatting (`[ ]` vs `[x]` or similar)

**Rationale**: Core feature requirement and demonstrates attention to specification details.

## Enforcement & Compliance

### Specification Adherence

**MUST**: Every spec file in `specs/<feature>/spec.md` MUST include:
- "Constitution Compliance" section confirming adherence to this constitution
- Reference to specific constitution sections relevant to the feature
- Explicit statement of no violations or justified exceptions

**Template**:
```markdown
## Constitution Compliance

This specification adheres to The Evolution of Todo - Phase I Constitution (v1.0.0).

**Relevant Principles**:
- Zero Manual Human Coding: All implementation via Claude Code
- Spec-Driven Development: This spec is the source of truth
- Clean Code Mandatory: PEP 8, type hints, modularity

**Technical Constraints**:
- Python 3.13+, in-memory storage, CLI only, standard library only

**Feature Scope**: All features are within the locked Phase I scope (Add, View, Update, Delete, Mark Complete)

**Violations**: None
```

### Prompt Validation

**MUST**: Claude Code prompts MUST include:
- Excerpts from this constitution relevant to the task
- Reference to the task ID and spec version
- Explicit constraints (e.g., "Python 3.13 only, in-memory storage")

**Template for Prompts**:
```
Task: [TASK_ID] [TASK_DESCRIPTION]
Spec: specs/[feature]/spec.md v[VERSION]
Constitution: Phase I v1.0.0 - [RELEVANT SECTIONS]

Constraints:
- Python 3.13+, standard library only
- In-memory storage (list/dict)
- CLI only, no external dependencies
- Clean code: PEP 8, type hints, < 50 lines/function

Implementation:
[DETAILED TASK INSTRUCTIONS]
```

### Review Process

**MUST**: After code generation, verify:
1. ✅ No manual edits in `/src` (check git history)
2. ✅ Full feature coverage against spec
3. ✅ Constraint compliance (Python version, no files, no DB, no web)
4. ✅ Clean code standards (PEP 8, type hints, readability)
5. ✅ Error handling present and graceful
6. ✅ All five features implemented, no additional features

**MUST**: Document review results in `CLAUDE.md` or review log

**ON FAILURE**: If any check fails, iteration is required:
1. Update spec if requirements were ambiguous
2. Regenerate code with corrected prompt
3. Re-review until all checks pass

## Governance

### Amendment Process

This constitution may only be amended via a formal spec-driven process:

1. **Proposal**: Document proposed changes in `specs/constitution-amendment/spec.md`
2. **Justification**: Explain why current constitution is insufficient
3. **Impact Analysis**: List all affected specs, tasks, and code
4. **Approval**: Explicit approval required before changes
5. **Migration Plan**: Define how existing work transitions to new rules
6. **Version Update**: Increment version per semantic versioning rules
7. **Propagation**: Update all dependent templates and documentation

**MUST NOT**: Amend constitution mid-implementation without completing this process

**Rationale**: Constitution stability prevents arbitrary rule changes and ensures deliberate governance evolution.

### Versioning Policy

**Version Format**: MAJOR.MINOR.PATCH (Semantic Versioning)

**MAJOR** (X.0.0): Breaking changes
- Principle removal or redefinition
- Scope changes (adding/removing locked features)
- Constraint changes (language, storage, dependencies)

**MINOR** (x.Y.0): Additive changes
- New principles added
- New sections added
- Expanded guidance without breaking existing work

**PATCH** (x.y.Z): Non-breaking refinements
- Clarifications and wording improvements
- Typo fixes
- Example additions
- Formatting changes

**Current Version**: 1.0.0
**Ratified**: 2025-12-31
**Last Amended**: 2025-12-31

### Compliance Review

**Frequency**: After each major milestone (spec complete, plan complete, tasks complete, implementation complete)

**Review Questions**:
1. Are all specs compliant with current constitution?
2. Do all Claude Code prompts reference the constitution?
3. Is all code in `/src` AI-generated only?
4. Are all five features implemented, no more, no fewer?
5. Are all technical constraints satisfied?
6. Are all architectural guidelines followed?

**ON VIOLATION**:
1. Document the violation
2. Determine if constitution amendment is needed or if work must be corrected
3. If correction: regenerate non-compliant work
4. If amendment: follow amendment process

**Rationale**: Regular compliance checks prevent drift and ensure constitution remains the authoritative governance document.

---

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
