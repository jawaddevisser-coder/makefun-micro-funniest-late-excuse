"""Funniest late excuse entry for make.fun.

Writes the excuse to /output/entry.txt for the judge.
"""
import os

# One sentence, 109 characters: an absurd excuse for walking in late.
LINE = "Sorry I'm late \u2014 my GPS and a roundabout are in a custody battle over my route, and today the roundabout won."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
