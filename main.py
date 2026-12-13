#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun entry).

Writes a short DIY inspired-by recipe for Baccarat Rouge 540 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = """Baccarat Rouge 540 Home Recipe (10 g concentrate, 20% EDP)

Weigh on a 0.01 g scale in grams, never drops. Top 35%: bergamot EO 3.20 g (32%), saffron absolute 0.30 g (3%). Heart 23%: jasmine absolute 0.80 g (8%), amberwood 1.00 g (10%), ambergris accord 0.50 g (5%). Base 42%: ambroxan 3.00 g (30%), fir balsam 0.60 g (6%), cedarwood EO 0.40 g (4%), sugar-cane absolute 0.15 g (1.5%), oakmoss absolute 0.05 g (0.5%). Total 10.00 g = 100%.

Mix in order: melt ambroxan in bergamot first, crystals need citrus oil to dissolve; add heart, then base, stir 2 min each. Dilute: 10 g concentrate + 40 g perfumer's alcohol = 50 g EDP. Macerate 4 weeks, cool and dark, 18-22 C; shake daily wk 1.

Wear: bergamot 30 min, saffron-jasmine heart 2-4 h, ambroxan-amberwood base 8-12 h. Two sprays, pulse points. Too sharp? Rest a week, bergamot mellows. Too flat? Add 0.05 g ambroxan, rest 3 days. Oakmoss is 0.1% finished, the IFRA limit, never more. Patch-test first; store dark, use within 12 months."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    if not 1 <= len(data) <= 1000:
        raise SystemExit("entry must be 1-1000 characters, got %d" % len(data))
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(path, 0o644)  # umask must not downgrade the output mode


if __name__ == "__main__":
    main()
