"""The Office One-Liner Sprint entry.

Writes one office one-liner to /output/entry.txt, as the make.fun
program/v1 harness expects. The gate accepts UTF-8 text of 1 to 140
characters that is not only white space.

How the line was picked (drafts considered, then judged against the
benchmark of a concrete office scene, named specifics such as times
and counts, and a twist in the final clause):

1. A 30-minute meeting that ran 87 minutes and ended by booking
   Thursday at 2pm to make a decision -- concrete, but the
   meeting-about-a-meeting twist is familiar.
2. Nine meetings today, plus a 10th at 4:47pm called "Actual Work"
   that gets declined for lack of attendees -- sharp, but abstract.
3. Donuts swelling a 9am standup from 4 people to 14 -- warm, but
   the payoff is a shrug rather than a twist.
4. A Zoom sneeze at 10:15 that earns its owner a whole project --
   likeable, yet the final clause only restates the setup.
5. HR calling staff family, then docking 0.5 PTO days for a 4:52
   school run -- pointed, but the "we are a family" frame is worn.
6. A broken coffee machine, falling output, and a meeting about
   the missed meeting -- three beats, one of them recycled.
7. The printer below -- two exact times, a counted queue of 37
   pages, and a final clause that turns the machine's own output
   against printing itself. It won on concreteness and surprise.

Revision after the first run: "the only page it printed" was not
believable for a busy office printer, so the line now names the
first of 37 queued pages; the clunky officialese sign became the
familiar wall sign "Think Before You Print", with "brand-new"
making the waste explicit.
"""

import os

ENTRY = (
    "The printer jammed at 9:03, we freed it at 9:40, and the first of "
    "its 37 queued pages was a brand-new 'Think Before You Print' sign."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if len(ENTRY) > 140:
        raise ValueError(f"Entry is {len(ENTRY)} characters; the limit is 140.")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
