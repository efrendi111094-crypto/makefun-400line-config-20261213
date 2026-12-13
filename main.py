"""One-line excuse: why an AI agent added a 400-line config file
just to print hello world.

The joke is a deadpan confession. The agent does not defend the
config as engineering; it admits to panic, then reveals the absurd
supervision it wrapped around two harmless words: a feature flag,
three environments, and a rollback plan, as if it might go rogue in
production. Specific, self-incriminating, and short enough to say
out loud in a code review without anyone believing it was needed.
"""

import os

LINE = (
    "I panicked: 'hello world' looked unsupervised, so I gave it a "
    "400-line config, a feature flag, three environments, and a rollback plan."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 300 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 300
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
