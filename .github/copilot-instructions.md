# Copilot instructions for this repository

## Summary
- Workspace root: `d:\Projects\AI\cat_crawler`.
- Project: Python-based cat crawler application (inferred from repository name); currently only has venv/, no source code.

## Guiding Principles
- Never modify or add files under `venv/` - treat as managed environment.
- Ask human owner before scaffolding major components when repo lacks source files.

## Development Workflow
- Confirm workspace contents with file listings (e.g., list `.` and `venv/`).
- Use venv interpreter for Python: `venv\\Scripts\\python.exe`.
- Activate venv via PowerShell: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\\venv\\Scripts\\Activate.ps1`.
- Run examples: `venv\\Scripts\\python.exe -m pip install -r requirements.txt; venv\\Scripts\\python.exe src\\main.py`.

## Project Structure (Proposed)
- Ask before creating; minimal layout:
  - `README.md` — project intent and run steps.
  - `requirements.txt` — pinned dependencies.
  - `src/` — application code (e.g., `src/main.py`).
  - `tests/` — unit tests (e.g., `tests/test_smoke.py`).

## Conventions
- No convention files (pyproject.toml, requirements.txt) found - do not assume frameworks, linters, or CI.
- Use Windows-friendly paths and PowerShell commands.

## File Creation
- When creating files, add a short `README.md` documenting how to run using venv on Windows.
