"""Write the 3 A.M. cat text to /output/entry.txt.

Mechanism: institutional fraud alert, not the hungry-cat cluster
and not the ex-as-gatekeeper rebuild. A bank freezes the card,
the cat is the spender the human must vouch for, and a raccoon
threat closes the line instead of an explained joke.
"""

import os

LINE = (
    "3:08am your bank froze your card over my $47 salmon. "
    "confirm it was me. the raccoons have our address.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
