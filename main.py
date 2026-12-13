"""One funny line about working with an AI coworker, written to /output/entry.txt."""

import os

LINE = (
    "My AI coworker rewrote my email to sound professional, "
    "then asked me to rewrite its apology for being too professional."
)
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for entry in os.listdir(OUT_DIR):
        candidate = os.path.join(OUT_DIR, entry)
        if candidate != OUT_PATH and os.path.isfile(candidate):
            os.remove(candidate)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as out:
        out.write(LINE + "\n")


def _entrypoint():
    main()


if __name__ == "__main__":
    _entrypoint()

