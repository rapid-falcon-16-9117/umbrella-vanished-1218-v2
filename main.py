import os
from pathlib import Path

EXCUSE = (
    "I'm so sorry, Mara — I didn't vanish, you left me dripping in taxi 482 at 6:10 "
    "after 4 winters of keeping your coat dry. I'll fold myself small, ride back alone, "
    "and wait by your door; please, next rain, let me get wet first."
)

def main():
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
