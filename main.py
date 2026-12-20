"""Write a one-line, two-star alarm clock review to /output/entry.txt."""

import os

ENTRY = (
    "★★☆☆☆ Its snooze button knows my thumbprint better than my phone, "
    "yet its 6:30 shriek still treats me like I broke into my own bed."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
