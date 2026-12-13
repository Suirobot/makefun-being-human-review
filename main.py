"""One-line review of being human: graphics, battery, knees."""

import os

ENTRY = (
    "Stunning graphics, dreadful battery: eight hours charging nightly, "
    "eyes leak during emotional updates, and the knees were clearly a "
    "limited-time part. ★★☆☆☆"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
