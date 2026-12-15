"""5 A.M. alarm entry: one text from the clock, capped at 140 chars.

The clock defends its own record and blames the snooze button as a
coworker who keeps covering for the owner. The brief wants the line
to end with a period, so that is checked explicitly.
"""
from pathlib import Path

GREETING = "It's 5 a.m."
DEFENSE = "I did my one job beautifully;"
ACCUSATION = "the snooze button is the coworker who keeps signing your timesheet."

ALARM_TEXT = " ".join([GREETING, DEFENSE, ACCUSATION])
CAP = 140


def check_alarm_text(text: str) -> str:
    if "\n" in text:
        raise ValueError("alarm text must stay on one line")
    if len(text) > CAP:
        raise ValueError(f"alarm text is {len(text)} chars, cap is {CAP}")
    if not text.endswith("."):
        raise ValueError("alarm text must end with a period")
    if "5 a.m." not in text:
        raise ValueError("alarm text forgot what time it is")
    return text


def deliver_alarm_text(text: str) -> Path:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output destination for alarm-5am")


if __name__ == "__main__":
    print(deliver_alarm_text(check_alarm_text(ALARM_TEXT)))
    print(ALARM_TEXT)
