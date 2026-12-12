"""Write one funny line: the excuse this Wi-Fi router gave for dropping you."""

import os

LINE = (
    "My green light blinked SOS at Mrs Chen's microwave, it blinked "
    "back, and I dropped you out of respect."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
