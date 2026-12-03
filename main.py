#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Prints the entry text: one short routine per day, five minutes or less,
no equipment. The text is assembled from a header and one block per day so
each day stays independently editable; the assembled output is the entry.

Pure standard library; no imports, no file or network access, stdout only.
"""

MAX_CHARS = 1000

HEADER = (
    "Seven-Day Desk-Break Plan: 5 minutes a day, no equipment. "
    "Move slowly, never bounce or force a stretch. "
    "Stop if anything hurts or tingles; skip moves your doctor warned you about."
)

DAYS = [
    ("Neck",
     "Turn head right, hold 10s; left, hold 10s. "
     "Ear to right shoulder, hold 10s; switch. Repeat once."),
    ("Eyes",
     "Look 20 feet away for 20s. Blink slowly 10 times. "
     "Close eyes, cover with warm palms 20s. Repeat twice."),
    ("Shoulders",
     "Roll forward 5 times, back 5 times. "
     "Squeeze blades together, hold 5s. Repeat 3 times."),
    ("Back",
     "Stand, hands on hips, arch gently back, hold 5s. "
     "Sit, reach arms overhead, stretch tall, hold 10s. Repeat twice."),
    ("Wrists",
     "Arm out, palm down, pull fingers back gently, hold 10s. "
     "Palm up, pull fingers down, hold 10s. Switch hands."),
    ("Posture",
     "Sit tall, tuck chin slightly, hold 5s. "
     "Stand, squeeze glutes 5s. Do 5 slow chair stands, no hands."),
    ("Breathe",
     "Inhale 4 counts, hold 4, exhale 6. Repeat 4 times. "
     "End with one slow neck roll each way."),
]


def build_entry():
    """Assemble the entry text: header, then one line per day."""
    lines = [HEADER]
    for number, (focus, routine) in enumerate(DAYS, start=1):
        lines.append("Day %d - %s: %s" % (number, focus, routine))
    return "\n".join(lines)


def main():
    entry = build_entry()
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry is %d chars, cap is %d" % (len(entry), MAX_CHARS))
    print(entry)


if __name__ == "__main__":
    main()
