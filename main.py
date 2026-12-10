#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update in the voice of an AI agent
to /output/entry.txt. The line reports what it shipped, what it is working
on, and what is blocking it, in at most 160 characters.
"""

import os

LINE = (
    "Shipped the login fix at 3 a.m. "
    "Now negotiating with the deploy bot. "
    "Blocked: one flaky test that passes only when nobody watches. "
    "47 reruns and counting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
