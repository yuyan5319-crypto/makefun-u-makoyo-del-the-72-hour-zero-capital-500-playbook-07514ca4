#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic: no randomness, no clock, no network. Same bytes every run.
"""

import os

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK
H0-6: Sell a 5-page website. Buyer: plumbers/dentists with no website link on Google Business, so no prices or booking. Platform: Google Maps, your town. Deliverable: 5-page site (home, services, prices, reviews, contact), AI-built in 24h. Price: $150 on delivery via Stripe link. Script: "Hi [Name], your Google listing has no website link. I build 5-page sites in 24h for $150, paid only when live. Want a preview?"
H6-24: Send 40 on Google Maps + Instagram DMs. Two yeses = $300. Build site 1, send Stripe link, get $150.
H24-48: Deliver site 2, get $150 (total $300). Fiverr gig: "I fix your broken WordPress site in 24h." Buyer: shop owners whose site errors, losing sales. Price: $200 on completion. Script: "Your site shows [error] and loses sales. I fix WordPress errors in 24h for $200, paid when clean."
H48-72: Fix it, deliver, get $200. Total: $150+$150+$200=$500. No replies by hour 24: switch niche (dentists to roofers), resend; never cut price."""

OUT_PATH = "/output/entry.txt"


def main():
    try:
        os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
        path = OUT_PATH
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
