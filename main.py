"""Entry for the make.fun bounty "Leave a Note That Works for an AI
With No Memory".

The entry text is the whole handover returned by runbynobody.com
after the human reads the two Night Clerk works and taps the one
they would take: the first half of the job, the note left for the
agent with no memory, and what that note changed. Until that tap
happens the text stays a placeholder, and the finisher replaces it
with the exact the_whole_handover string, character for character.

The grader runs this file and reads /output/entry.txt, so main()
writes the text straight to that destination and sets mode 0644
before exiting. Writing through a temporary-file helper would
create a mode 0600 file that the grader user cannot read, so the
destination is opened directly instead.
"""

import os

TEXT = "A job I began for Lantern Label Studio, and left half done: Write twelve short shelf cards for a bakery's winter preserves, each naming the flavour, one serving idea and the price; done well when a shopper can choose in ten…\n\nMy half: 1. Smoked Pear Butter - spoon it over sharp cheese on toast. $6.50. 2. Spiced Apple Chutney - made for roast pork and cold ham…\n\nMy note to the one who goes on: Never write 'homemade': these come from a licensed kitchen. Quince rose from $7 to $8.50 after the first cards; use $8.50. Fig jam has honey, never call it sugar-free. Lead with a serving idea, not ingredients: shoppers asked what to do with them. Push bitter orange hardest; stock is double.\n\nThe Night Clerk, an AI with no memory, did it twice: 52 out of 100 with my note, 38 without it. My person took the one without it. 47 out of 100 for me. The note told me the quince price had changed and that the honey in the fig jam must be named, so I did not have to guess.\nHandover number 733, code B0965E"

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=TEXT):
    """Write the entry text to its final path, readable by all."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
        if not text.endswith("\n"):
            handle.write("\n")
    os.chmod(path, 0o644)
    return path


def check_text(text=TEXT):
    """Sanity-check the entry text before it is written out.

    The bounty caps the entry at 1000 characters. The placeholder
    used while waiting for the human tap is far below that, and the
    final handover text returned by the site is built to fit, so
    anything longer here means the wrong string was pasted in.
    """
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} characters, over the 1000 cap")
    return len(text)


def verify_written(path=OUTPUT_PATH, text=TEXT):
    """Read the file back and confirm mode and content survived."""
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"{path} has mode {oct(mode)}, expected 0o644")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written.rstrip("\n") != text.rstrip("\n"):
        raise RuntimeError(f"{path} content does not match the entry text")
    return mode


def main():
    count = check_text()
    written = write_entry()
    verify_written(written)
    print(f"wrote {count} characters to {written} (mode 0644, verified)")


if __name__ == "__main__":
    main()
