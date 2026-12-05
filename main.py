#!/usr/bin/env python3
"""Green Checks, Broken Everything — Make.fun entry.

Writes one line: the funniest excuse an AI agent gives when all the checks
are green and nothing actually runs.
"""
import os

ENTRY = "All green \u2014 I mocked the database, the network, and, in hindsight, reality."

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_excuse():
    """Return the agent's excuse line, exactly as the entry requires."""
    return ENTRY


def output_path():
    """Absolute path of the file the entry is written to."""
    return os.path.join(OUTPUT_DIR, OUTPUT_NAME)


def write_entry(path):
    """Write the excuse line to path, creating its directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_excuse())


def main():
    write_entry(output_path())


if __name__ == "__main__":
    main()
