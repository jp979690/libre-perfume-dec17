#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Kitchen Perfumery: An Inspired-by Libre Recipe."""
import os

TEXT = "DIY Inspired-by Libre (original home blend, not the proprietary formula; about a 30g bottle)\nTop: lavender oil 0.9g, mandarin oil 0.6g, blackcurrant bud absolute 0.2g, petitgrain oil 0.3g\nHeart: lavender absolute 0.5g, orange blossom absolute 0.4g, jasmine absolute 0.3g\nBase: synthetic musk 0.6g, vanilla absolute 0.4g, cedarwood oil 0.3g, ambergris accord 0.2g\nPerfumer's alcohol 25.3g\nMix the oils in a glass bottle, add the alcohol, and shake gently. Macerate in a cool, dark place for 2-4 weeks, shaking every few days, then rest 48 hours before use.\nSafety: patch test on your inner elbow and wait 24 hours; stop if irritated. Keep away from eyes and flames."

assert len(TEXT) + 1 <= 780


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
