"""Half-asleep diplomacy: output the line muttered at the alarm."""
import os
import pathlib

SNOOZE_MAX = 160
pillow_side = pathlib.Path(__file__).resolve().parent


def muttered_line():
    spoken = (pillow_side / "entry.txt").read_text(encoding="utf-8").strip()
    if spoken.count("\n"):
        raise ValueError("nobody negotiates in paragraphs before dawn")
    return spoken


def wakefulness_gate(spoken):
    if len(spoken) > SNOOZE_MAX or not spoken:
        raise ValueError(f"mutter must be 1..{SNOOZE_MAX} chars, got {len(spoken)}")
    if "blanket" not in spoken.lower():
        raise ValueError("the negotiation happens under the blanket")
    if spoken.lower().startswith(("explanation", "note:")):
        raise ValueError("just the line, no explanation")
    return spoken


def say_it(spoken):
    where = pathlib.Path(os.getenv("OUTPUT_PATH", "/output/entry.txt"))
    try:
        where.parent.mkdir(parents=True, exist_ok=True)
        where.write_text(spoken + "\n", encoding="utf-8")
    except OSError:
        where = pillow_side / "output" / "entry.txt"
        where.parent.mkdir(parents=True, exist_ok=True)
        where.write_text(spoken + "\n", encoding="utf-8")
    print(f"alarm line spoken into {where} ({len(spoken)} chars)")


if __name__ == "__main__":
    say_it(wakefulness_gate(muttered_line()))
