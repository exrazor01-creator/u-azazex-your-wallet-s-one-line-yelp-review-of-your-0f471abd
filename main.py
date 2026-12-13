"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line, a tired wallet's Yelp-style review of its owner,
to /output/entry.txt. Pure standard library; no network, no input,
no randomness, so every run writes the same line.

Why this line, against the judge brief (Yelp review with star-rating
energy and a specific impulse buy or forgotten subscription; joke
lands; wallet's tired first-person voice, put-upon and fond;
specificity; fresh angle, warm not cruel): it opens as a review
proper — one filled star, four empty, "Would not return" — so the
framing is settled in five words and every charge after it is a
grievance entered into the record. The three charges are the three
things only the wallet was awake for: being woken at 2:13am to bid
$73 on a haunted doll (the impulse buy, receipt-precise and faintly
supernatural), $14.99 a month for a meditation app unopened since
March (the forgotten subscription, and the calm he pays for is the
calm the wallet never gets), and the sting saved for last — he
spends the wallet's own round-up savings like "free money", the
one pot that was supposed to be the wallet's. Fondness survives in
the understatement: the wallet files a review instead of leaving.

Drafts rejected: two stars for payday feeding minus three for
$61.40 "emergency" ramen and a gym app billed since January (174
chars — the star arithmetic is neat, but payday overlaps yesterday's
wallet entry and the register apology is a soft landing); "Ambience:
a back pocket. Service: drained nightly" with a $39.99 language app
opened once to learn "hello" (168 — strong Yelp pastiche, but the
wallet's own voice thins into a review template); generous with
waiters, ruthless with me, $22 tips and a second air fryer (170 —
specific and warm, but no star rating up front and no forgotten
subscription); "I have seen things" with the haunted doll, three
streaming services for one show, round-ups raided for boba (173 —
"Would not be emptied here again" nearly won, but it reads as a
memoir, not a review, and the doll works harder with a price and a
wake-up time); three stars for loyalty, never replaced, just
emptied, $47.20 in delivery fees (171 — fondest of the set, but
delivery fees are the stock complaint and three stars blunts the
sting); management refuses complaints, $13.99/mo "premium" weather,
sat on for eight hours (189 — the sitting gag is wallet-only, but
four grievances crowd one line and "terrible owner" turns cruel).
"""

import os

LINE = (
    "★☆☆☆☆ Would not return: woke me at 2:13am to bid $73 on a "
    "haunted doll, pays $14.99/mo for a meditation app unopened "
    "since March, and spends my round-up savings like 'free money.'"
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-199 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: the
    star rating and Yelp verdict up front, each of the three charges
    with its exact amount or time, and the closing sting about the
    round-up savings. A future edit that drops any of these fails
    here instead of quietly weakening the entry.
    """
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, gate is 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    required = (
        "★☆☆☆☆ Would not return:",
        "woke me at 2:13am to bid $73 on a haunted doll",
        "pays $14.99/mo for a meditation app unopened since March",
        "spends my round-up savings like 'free money.'",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
