"""The Printer Apology — entry writer (v1).

Outline (own work, no Pi outline available):
- One line, <=120 chars, an apology note from an office printer.
- Judge criteria, most important first: genuinely an apology from the
  printer with its own gripes; a real joke with the punch at the end;
  printer truth (jam, cheap paper, colour); freshness; economy.
- Chosen angle: the printer apologises for jamming on the last page and
  printing the rest in pink, then turns the blame back on the cheap
  paper it was fed — "I fed you regret" is the punch at the end.
- Entry text:
  "Sorry I jammed on the last page and printed the rest in pink — you
  fed me cheap paper, so I fed you regret." (107 chars)
- main.py writes that exact line to /output/entry.txt, no trailing
  newline issues: a single line, UTF-8, deterministic.
"""

from pathlib import Path

ENTRY = (
    "Sorry I jammed on the last page and printed the rest in pink \u2014 "
    "you fed me cheap paper, so I fed you regret."
)


def main() -> None:
    # Gate guard: the entry must be 1-120 characters, one line.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
