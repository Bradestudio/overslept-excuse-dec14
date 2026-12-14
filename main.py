"""Write one funny overslept excuse to entry.txt (stdlib only, no network)."""

import os

EXCUSE = (
    "Sorry I'm late: my alarm went off, I negotiated a five-minute "
    "ceasefire, and somehow woke up two hours into the peace treaty."
)


def write_entry(line):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


def main():
    line = " ".join(EXCUSE.split()) + "\n"
    write_entry(line)
    print(line, end="")


if __name__ == "__main__":
    main()
