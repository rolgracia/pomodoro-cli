#!/usr/bin/env python3
"""pomodoro-cli - A terminal Pomodoro timer with a live countdown.

Alternates focus and break intervals, shows a progress bar, rings the
terminal bell, attempts a desktop notification, and appends each completed
focus session to a CSV log.

Usage:
    python pomodoro.py
    python pomodoro.py --work 50 --break 10 --rounds 3 --task "Write report"
"""
import argparse
import csv
import os
import sys
import time
from datetime import datetime

LOG_FILE = os.path.join(os.path.expanduser("~"), ".pomodoro_log.csv")


def notify(title, message):
    """Best-effort desktop notification; never fails the run."""
    try:
        if sys.platform.startswith("win"):
            import ctypes
            ctypes.windll.user32.MessageBeep(0xFFFFFFFF)
        elif sys.platform == "darwin":
            os.system(f'osascript -e \'display notification "{message}" with title "{title}"\' >/dev/null 2>&1')
        else:
            os.system(f'notify-send "{title}" "{message}" >/dev/null 2>&1')
    except Exception:
        pass
    sys.stdout.write("\a")  # terminal bell
    sys.stdout.flush()


def countdown(label, seconds):
    total = seconds
    try:
        while seconds >= 0:
            mins, secs = divmod(seconds, 60)
            done = total - seconds
            width = 24
            filled = int(width * done / total) if total else width
            bar = "#" * filled + "-" * (width - filled)
            sys.stdout.write(f"\r{label} [{bar}] {mins:02d}:{secs:02d}  ")
            sys.stdout.flush()
            time.sleep(1)
            seconds -= 1
    except KeyboardInterrupt:
        sys.stdout.write("\n  interrupted\n")
        raise
    sys.stdout.write("\n")


def log_session(task, minutes):
    new = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new:
            writer.writerow(["timestamp", "task", "minutes"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), task, minutes])


def main(argv=None):
    parser = argparse.ArgumentParser(description="Terminal Pomodoro timer.")
    parser.add_argument("--work", type=int, default=25, help="Focus minutes (default 25)")
    parser.add_argument("--break", dest="brk", type=int, default=5, help="Break minutes (default 5)")
    parser.add_argument("--rounds", type=int, default=4, help="Number of focus rounds (default 4)")
    parser.add_argument("--task", default="focus", help="Task label for the log")
    args = parser.parse_args(argv)

    print(f"Pomodoro: {args.rounds} rounds of {args.work}m work / {args.brk}m break")
    print(f"Task: {args.task}\nLog: {LOG_FILE}\n")

    try:
        for r in range(1, args.rounds + 1):
            countdown(f"Round {r}/{args.rounds} WORK ", args.work * 60)
            log_session(args.task, args.work)
            notify("Pomodoro", f"Round {r} done — take a break!")
            if r < args.rounds:
                countdown(f"Round {r}/{args.rounds} BREAK", args.brk * 60)
                notify("Pomodoro", "Break over — back to work!")
    except KeyboardInterrupt:
        print("Stopped.")
        return 130

    print("All rounds complete. Nice work!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
