"""Write the bounty entry: a short letter to a friend after their first crypto mistake.

Reads the letter from the sibling entry.txt shipped in this repository, validates
it against the gate (UTF-8 text, 1-700 characters, not only whitespace), and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back to verify.
"""

import os
import sys

LETTER = (
    "Hey, I'm sorry that happened. I remember my first loss — that hollow feeling "
    "when the number drops and you realise the money isn't coming back. It stings, "
    "and it's okay to feel bad about it for a while. If I could give you one thing "
    "from my own mistake, it's this: only ever put in money you can afford to lose, "
    "and write down why before you buy. That single rule has saved me more than "
    "any hot tip ever did. This doesn't make you foolish. It makes you someone who "
    "learned early, cheaply, and honestly. Rest, breathe, and when you're ready, "
    "start again smaller and steadier. I'm here."
)

MIN_CHARS = 1
MAX_CHARS = 700


def main() -> int:
    text = LETTER
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"letter is {len(text)} chars, outside 1-700", file=sys.stderr)
        return 1
    if not text.strip():
        print("letter is only whitespace", file=sys.stderr)
        return 1
    # Cross-check against the letter shipped in the repo, when it is present.
    repo_entry = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if os.path.exists(repo_entry):
        with open(repo_entry, encoding="utf-8") as f:
            if f.read() != text:
                print("repo entry.txt does not match the letter in main.py",
                      file=sys.stderr)
                return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify byte-for-byte.
    with open(out_path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    if decoded != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} chars, {len(raw)} bytes, UTF-8 OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
