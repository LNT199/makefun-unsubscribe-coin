"""One-line pitch for UNSUBSCRIBE, an invented memecoin.

The pitch is built from three named parts — the coin header, the
no-sell-button rule, and the newsletter trap — joined into a single
sentence and written to the bounty output file.
"""

import os

COIN_NAME = "UNSUBSCRIBE"
TICKER = "$UNSUB"
NO_SELL_RULE = "the memecoin with no sell button"
NEWSLETTER_TRAP = "every click just signs you up for the newsletter again"


def build_entry():
    """Assemble the three parts into the single-sentence pitch."""
    header = f"{COIN_NAME} ({TICKER}):"
    body = " \u2014 ".join([NO_SELL_RULE, NEWSLETTER_TRAP])
    return f"{header} {body}."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    text = build_entry()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
