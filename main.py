import os
from pathlib import Path

MAX = 140
LINE = "Hi, it's 5 a.m. Your optimism from last night asked me to be gentle, so: no."

def main() -> None:
    assert 1 <= len(LINE) <= MAX, f"line is {len(LINE)} chars, max {MAX}"
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith(".")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
