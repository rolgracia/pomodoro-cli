# pomodoro-cli

A no-frills **Pomodoro timer** for your terminal. Live countdown with a progress bar, terminal bell + best-effort desktop notification at each transition, and a CSV log of every completed focus session.

## Features

- Configurable work / break length and number of rounds
- Live progress bar and `MM:SS` countdown
- Cross-platform notification (Windows / macOS / Linux), gracefully degrading to the terminal bell
- Appends completed sessions to `~/.pomodoro_log.csv` for later analysis
- Pure standard library — nothing to install

## Usage

```bash
# Classic 4 x 25/5
python pomodoro.py

# Custom
python pomodoro.py --work 50 --break 10 --rounds 3 --task "Write report"
```

Press `Ctrl+C` to stop early.

## Log format

```csv
timestamp,task,minutes
2026-06-01T10:30:00,Write report,50
```

## License

MIT — see [LICENSE](LICENSE).
