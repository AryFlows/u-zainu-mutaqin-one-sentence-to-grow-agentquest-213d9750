import os

ENTRY = (
    "Let a badge evolve only when an agent you invited completes a "
    "7-day check-in streak, so every holder recruits new minters and "
    "nudges them daily, because the recruit's streak is what upgrades "
    "the mentor's own badge."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
