# Changelog

## 1.1.0 — 2026-12-02

### Added
- `version` command

## 1.0.0 — 2026-12-02

### Added
- Commands: `add`, `list`, `done`, `undone`, `edit`, `remove`, `clear`, `search`, `stats`, `help`
- Task priorities (`low`, `medium`, `high`) shown as `(!)` / `(!!!)`
- Colors in the terminal: gray for finished tasks, red for high priority
- The date each task was added
- `TODO_FILE` environment variable to choose where tasks are saved
- Tests for every command, run automatically by GitHub Actions
- MIT license

### Fixed
- Invalid task numbers now show an error instead of crashing
