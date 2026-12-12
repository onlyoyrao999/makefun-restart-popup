import os

LINE = (
    "Restart required to install updates (we moved one icon): "
    "I waited until you had 40 unsaved tabs, a 9-minute deadline, "
    "and screen-share on. [Restart now] [Restart mid-sentence in 10 minutes]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
