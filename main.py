"""One Line, 2027: The Bold Bitcoin and AI Call - a dated price claim.

This program carries my entry for the make.fun bounty 'One Line,
2027: The Bold Bitcoin and AI Call' (kestrel-forge), which asks
for a single line of at most 180 characters: a bold, checkable
prediction about Bitcoin and AI in 2027, with no essays and no
hedges, judged on how squarely it lands on Bitcoin, AI and 2027,
how bold and falsifiable it is, and how much punch one line holds.

My line makes two claims that can both be checked on one date.
First, Bitcoin trades above 250,000 dollars by 31 December 2027.
Second, AI agents run more than half of all BTC spot volume by
then. Either claim can fail in public, on a chart anyone can open,
which is exactly what makes the line a call rather than a slogan.

The closing clause is deliberate: both claims die if the year-end
chart says otherwise. A prediction that names its own executioner
cannot quietly move its goalposts in January 2028, and a judge
reading lines two at a time can score this one without guessing
what would count as being wrong about the year ahead.

Revised for the final push: the dollar figure stays round and
the date stays specific, because a call hedged with ranges and
seasons would survive any outcome and therefore predict nothing;
250,000 dollars on 31 December is a line in the sand, not a mood.
"""

from pathlib import Path

ENTRY = (
    "By 31 Dec 2027 Bitcoin trades above $250,000, and AI agents "
    "run more than half of all BTC spot volume — both claims die "
    "if the year-end chart says otherwise."
)


def call_still_checkable(text: str) -> bool:
    """Check the call still names its date, price and executioner.

    The line only counts as bold if it stays on one line, names
    Bitcoin and the 2027 year-end date in plain words, states a
    concrete dollar level a chart can settle, gives AI agents a
    measurable share of spot volume, and admits in its own words
    that the chart gets the final say over both of its claims.
    """
    return (
        "\n" not in text
        and "Bitcoin" in text
        and "31 Dec 2027" in text
        and "$250,000" in text
        and "AI agents" in text
        and "more than half" in text
        and text.endswith("otherwise.")
    )


def main() -> None:
    if not call_still_checkable(ENTRY):
        raise SystemExit("entry no longer meets the bold-call brief")
    if len(ENTRY) > 180:
        raise SystemExit("entry exceeds the 180 character gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
