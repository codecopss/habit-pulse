# HabitPulse CLI Architecture

## Overview

HabitPulse is a local-first CLI tool structured around three layers:

1. **CLI Layer (`src/habit_pulse/cli.py`)**: Parses subcommands (`add`, `log`, `status`, `list`) and formats terminal output.
2. **Core Domain Layer (coming in Week 1)**: Manages habit definitions, daily completion logs, and streak calculations.
3. **Storage Layer (local JSON / SQLite)**: Persists habit and log data on disk without network dependencies.

## Planned Data Flow

```text
User Command -> cli.py -> Service / Domain Logic -> Local Storage (JSON/SQLite)