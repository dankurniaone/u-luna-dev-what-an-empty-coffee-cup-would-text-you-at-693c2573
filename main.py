import os

LINE = (
    "Sari, three hours empty and you still lift me whenever your boss talks. "
    "I am a cup, not a hiding place. Refill me, or face her empty-handed."
)
assert 1 <= len(LINE) <= 160


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
