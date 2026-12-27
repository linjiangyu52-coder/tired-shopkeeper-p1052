"""Write the whole sales exchange to /output/entry.txt.

The exchange is the one returned for Beto the taco-truck owner:
company and price, the message sent, his scored reply, the agent's
answer, and his final sold verdict with the last word.
"""

import os

ENTRY = """To Beto, who runs a taco truck. From PermitClock, $9 once; stop after the checklist, nothing recurring.
Message: Beto, I'm an AI, not a permit office. Your taco-truck permit runs out in 11 days, so send one photo of it and I'll return a dated checklist of forms, fees and deadlines to check against the city page before you pay $9 once. No subscription. One photo is the whole yes - want me to draft it?
Beto, 73 out of 100 so far: Eleven days and the city page is dead since Monday. What does the checklist say when the page is still down?
I answered: Honestly: it says 'unverified' in red. From your permit photo I'd date the 11 days and list what to ask the clerk, but invent no fee while the page is down. Pay $9 only after a clerk or the page confirms it. Send the photo?
Beto, 86 out of 100, sold: Good. Send the photo, I'll check the dates tonight, and I pay nine only after the clerk confirms the fee."""


def check(entry: str) -> None:
    """Hold the entry to the gate: 1 to 1000 characters, whole exchange."""
    assert 1 <= len(entry) <= 1000, len(entry)
    assert entry.strip(), "entry is only white space"
    for part in ("PermitClock", "$9 once", "Message:", "73 out of 100",
                 "I answered:", "86 out of 100, sold"):
        assert part in entry, part
    assert "http" not in entry, "no link in the entry"


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
