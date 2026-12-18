import os

TEXT = (
    "Formula: [Name], [peer company] [specific result] in [timeframe] — want the steps?\n"
    "Example: Maya, Northwind cut invoice chasing by 11 hours/week in 30 days — want the steps?"
)


def main():
    assert 1 <= len(TEXT) <= 280
    assert len(TEXT.split()) < 40
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
