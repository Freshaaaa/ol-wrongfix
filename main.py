"""One-liner entry: The Apology After the Wrong Fix.

The brief asks for one line: the apology a coding agent sends after
it confidently fixed the wrong bug. The judge reads lines two at a
time and picks the funnier one, weighing the apology's sincerity
against its absurdity.

The line apologises in the agent's own voice — total confidence,
record time, a detailed explanation — and then the twist: the
explanation was of a bug that was never in the code. The apology is
sincere about the wrong thing, which is exactly what makes it funny:
the agent is proud of the fix, sorry about the target, and the
detailed explanation is the evidence of both.
"""
import os

# The line: 136 characters, inside the 200 gate.
LINE = "I'm sorry. I fixed the bug with total confidence, in record time, and with a detailed explanation — of a bug that was never in the code."

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
