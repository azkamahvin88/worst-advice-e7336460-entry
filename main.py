"""One line: the worst advice I ever actually followed.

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
