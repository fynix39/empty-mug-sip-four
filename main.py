import os

TEXT = (
    "You've lifted me to your mouth three times since 3 PM and acted "
    "surprised every time. I'm an empty mug, not a magic trick. "
    "Refill me; sip four can be real."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
