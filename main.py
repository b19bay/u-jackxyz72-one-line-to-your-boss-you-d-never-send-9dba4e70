import os

LINE = (
    "9:04 a.m.: you called the lunch poll 'urgent,' your 214th urgent "
    "this year; you've answered three. Marking this urgent too — "
    "my two weeks start when you reply."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
