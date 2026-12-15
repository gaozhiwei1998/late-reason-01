"""The Funniest Reason You Are Running Late Today — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 200 characters).

Specificity carries it: not 'my kid hid my shoe' but the kid joining the search party with the evidence on her hand. The puppet detail makes the scene visible in one beat, and the deadpan 'helped me look' is every parent's morning.
"""
import os

# Why this late excuse is built the way it is:
# - The culprit is a toddler, which buys instant
#   sympathy before any detail arrives.
# - She does not just hide the shoe, she joins the
#   search party, which is the real parental nightmare.
# - The shoe worn on her hand like a puppet makes
#   the whole scene visible in a single beat.
# - Ten minutes of helping quantifies the delay
#   without ever sounding like an exaggeration.
# - Deadpan delivery keeps it believable: this is
#   a report, not a performance.
LINE = "I'm late because my toddler hid one shoe, then helped me look for it for ten minutes while wearing it on her hand like a puppet."
# Gate from the competition rules: entry.txt, 1-200 characters, UTF-8.
GATE = 200


def write_entry(line, out_dir):
    """Validate the excuse against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
