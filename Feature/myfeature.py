"""FocusFlow: a small Pomodoro timer with local session tracking.

Run this file to start a 25-minute focus session. Use --help for options.
"""

import argparse
import json
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path


def read_history(path):
	try:
		value = json.loads(path.read_text(encoding="utf-8"))
		return value if isinstance(value, list) else []
	except FileNotFoundError:
		return []
	except (OSError, json.JSONDecodeError):
		print(f"Warning: couldn't read {path}; starting with empty history.", file=sys.stderr)
		return []


def write_history(path, sessions):
	path.parent.mkdir(parents=True, exist_ok=True)
	path.write_text(json.dumps(sessions, indent=2) + "\n", encoding="utf-8")


def show_stats(sessions):
	total = sum(int(item.get("minutes", 0)) for item in sessions)
	days = {item.get("day") for item in sessions}
	streak = 0
	current = date.today()
	while current.isoformat() in days:
		streak += 1
		current -= timedelta(days=1)

	print(f"Completed sessions: {len(sessions)}")
	print(f"Focused time:       {total // 60}h {total % 60}m")
	print(f"Current streak:     {streak} day{'s' if streak != 1 else ''}")
	if not sessions:
		print("Start a focus sprint to begin your stats!")


def focus_timer(minutes):
	duration = minutes * 60
	started = time.monotonic()
	print(f"Focus sprint: {minutes} minute{'s' if minutes != 1 else ''}. Ctrl+C to cancel.")
	try:
		while True:
			elapsed = int(time.monotonic() - started)
			remaining = max(0, duration - elapsed)
			progress = min(20, int(20 * elapsed / duration))
			bar = "#" * progress + "-" * (20 - progress)
			print(f"\r[{bar}] {remaining // 60:02d}:{remaining % 60:02d} remaining", end="", flush=True)
			if remaining == 0:
				print("\n\nSprint complete. Nicely done! \a")
				return True
			time.sleep(min(1, remaining))
	except KeyboardInterrupt:
		print("\nSprint cancelled; it wasn't added to your history.")
		return False


def main():
	parser = argparse.ArgumentParser(description="A friendly focus timer with local stats.")
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--stats", action="store_true", help="show totals and your current streak")
	mode.add_argument("--history", action="store_true", help="show recent completed sessions")
	parser.add_argument("-m", "--minutes", type=int, default=25, help="timer length from 1 to 240 minutes")
	parser.add_argument("--data", type=Path, default=Path.home() / ".focusflow.json",
						help="path for local session history")
	args = parser.parse_args()
	sessions = read_history(args.data)

	if args.stats:
		show_stats(sessions)
	elif args.history:
		if sessions:
			for item in sessions[-20:]:
				print(f"{item.get('completed_at', 'Unknown time')} — {item.get('minutes', '?')} min")
		else:
			print("No completed sessions yet.")
	elif not 1 <= args.minutes <= 240:
		parser.error("--minutes must be between 1 and 240")
	elif focus_timer(args.minutes):
		sessions.append({
			"day": date.today().isoformat(),
			"completed_at": datetime.now().astimezone().isoformat(timespec="minutes"),
			"minutes": args.minutes,
		})
		try:
			write_history(args.data, sessions)
			print(f"Session saved to {args.data}")
		except OSError as error:
			print(f"Couldn't save session history: {error}", file=sys.stderr)


if __name__ == "__main__":
	main()
