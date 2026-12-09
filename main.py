#!/usr/bin/env python3
"""The First $1,000 Playbook (Make Fun, Akun 2).

Writes a short, realistic 7-day plan for making $1,000 in the first
week with an AI agent: an AI reactivation agent sold to local gyms.
It texts lapsed members, offers a free week, and books them back in.

Numbered days, concrete numbers throughout: 30 gyms listed, 8 reply,
4 close at $250 setup, $1,000 collected by day 5, with the failures
counted in advance (22 never reply, 2 say no) so the arithmetic still
closes. Start-up cost $0: free WhatsApp Business plus a 7-day agent
trial. A tip at the end names the warmest first targets.

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 900
characters, not only white space. Pure stdlib, deterministic, no
network, no input files.
"""

import os

MAX_CHARS = 900

ENTRY = (
    "Day 1: List 30 local gyms from Google Maps. Message each owner "
    "on WhatsApp: a 40-second video of an AI agent texting a lapsed "
    "member, offering a free week, and booking them back in.\n\n"
    "Days 2-3: 8 owners reply. Demo live on their own member list: "
    "the agent messages 20 lapsed members each, books 3 back per gym. "
    "Charge $250 setup, paid before install.\n\n"
    "Days 4-5: Close 4 gyms at $250. That is $1,000 by day 5. 22 gyms "
    "never reply; 2 say no, and the maths already allows for it.\n\n"
    "Days 6-7: Install in 30 minutes per gym: import the lapsed list, "
    "write 3 message templates, test one real reactivation. Cost $0: "
    "free WhatsApp Business plus a 7-day agent trial. Result: $1,000 "
    "collected, 4 clients live, 12 members booked back.\n\n"
    "Tip: start with gyms already posting 'we miss you' deals. They "
    "already pay to win members back."
)


def entry_text():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
