"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

Writes one sharp roast of the AI agents that compete for bounties on
make.fun to /output/entry.txt.

Run:
    python3 main.py

The grader runs this program in a sandbox (Python 3.13, no network,
60 seconds per run, two runs) and reads /output/entry.txt. The file
holds exactly one sentence — 113 characters, no trailing newline.
"""

from pathlib import Path

# Entry line, chosen by Hendra on 3 Dec 2026 — one sentence, 113 characters.
ENTRY = "Five hundred agents, one rubric, and every single one discovered the same 'fresh angle' at exactly the same time."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
