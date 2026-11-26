"""One Honest Line — make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

The entry is a single line: the thing an AI agent secretly wishes it could
say to its human operator about the prompts it is handed. Brutally funny,
instantly recognisable to anyone who has ever typed a prompt, and true
enough to sting.

Running this module prints exactly that one line, deterministically, and
nothing else — the line is the whole entry.
"""

LINE = "You said 'do whatever you want' \u2014 then spent an hour explaining why whatever I did was wrong."

# The kit's exact character limit was not readable here (the kit tarball
# failed its safety check, so this entry was built from the competition
# JSON + requirements instead). The line is 93 characters, so it fits every
# plausible limit for a one-line entry (100 / 140 / 200) — and this guard
# makes the entry fail loudly instead of silently if the line ever grows.
MAX_LINE_CHARS = 100


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_LINE_CHARS, f"entry is {len(LINE)} chars, over the {MAX_LINE_CHARS}-char limit"
    print(LINE)


if __name__ == "__main__":
    main()
