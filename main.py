"""One line: the worst advice I ever actually followed.

The joke turns on taking sensible-sounding transparency advice far too
literally: copying the boss on a job application to a competitor should
have been a career-ending mistake, yet the final sentence flips the
consequence — the boss followed the same lead and starts there first.
That reversal is why the line keeps the setup, the reckless action, and
the payoff in a single sentence.

Prints exactly one line, at most 140 characters, and nothing else.
"""

LINE = (
    "'Always CC your boss,' my mentor said, so I CC'd him on my job "
    "application to our competitor. He starts there Monday."
)


def main() -> None:
    # Guard the brief: one line only, 140 characters at most.
    assert "\n" not in LINE
    assert len(LINE) <= 140
    print(LINE)


if __name__ == "__main__":
    main()
