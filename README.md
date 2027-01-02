# HabitPulse CLI

A lightweight command-line habit and daily streak tracker that stores entries locally and prints clean daily and weekly summaries.

## Planned Core Commands

- `habit-pulse add <name>` — Create a new habit to track.
- `habit-pulse log <name>` — Mark a habit as completed for today.
- `habit-pulse status` — View today's progress and active streaks.
- `habit-pulse list` — List all tracked habits.
- `habit-pulse health` — Verify that the CLI runs cleanly.

## Local Setup and Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
habit-pulse health
