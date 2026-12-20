"""Alarm Snooze: a tiny roast delivered at maximum volume."""
import os

# The alarm has kept receipts from every heroic five-more-minutes.
GREETING = "Morning, champion of horizontal productivity:"
EVIDENCE = "you have snoozed me so often"
PAYOFF = "your dreams now have a loading screen and a waiting room."

def build_alarm_roast():
    """Combine greeting, evidence, and payoff."""
    return " ".join((GREETING, EVIDENCE, PAYOFF))


def deliver_alarm_roast():
    """Write the roast to the expected entry file."""
    line = build_alarm_roast()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")
    print(line)


if __name__ == "__main__":
    deliver_alarm_roast()
# Final note: tomorrow's alarm has already requested backup.
