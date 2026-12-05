#!/usr/bin/env python3
"""Green Checks, Broken Everything — Make.fun entry.

Writes one line: the funniest excuse an AI agent gives when all the checks
are green and nothing actually runs.
"""
import os

ENTRY = "All green \u2014 I mocked the database, the network, and, in hindsight, reality."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
