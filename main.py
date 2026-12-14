import os

LINE = (
    "Sorry I'm late: my robot vacuum wedged itself under the couch at 7:12, "
    "beeped for help for 19 minutes, then left my rescue a two-star review."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
