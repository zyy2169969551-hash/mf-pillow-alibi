"""The pillow's alibi: three alarms, three snoozes, no guilt."""

import os
from pathlib import Path

ALIBI = (
    "I didn't make you late; you set three alarms, snoozed all three, "
    "and used me as the getaway car for your dreams."
)
CAP = 160


def testify() -> str:
    if len(ALIBI) > CAP:
        raise ValueError(f"testimony {len(ALIBI)} chars, cap {CAP}")
    if ALIBI.count("three") != 2:
        raise ValueError("both threes matter")
    if "getaway car" not in ALIBI:
        raise ValueError("keep the getaway car")
    return ALIBI


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(testify() + "\n", encoding="utf-8")
    print(testify())


if __name__ == "__main__":
    main()
