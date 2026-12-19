#!/usr/bin/env python3
"""Kitchen Libre: staged-top maceration perfume formula.

Mechanism: instead of macerating everything in one jar, the base and
heart accords rest with half the lavender for 14 days (Jar A), while
the bright top accord -- mandarin, blackcurrant, petitgrain and the
remaining lavender -- is prepared separately for 48 hours (Jar B) and
poured in last. Resting 7 more days after combining keeps the citrus
and lavender fresh over the warm base rather than flattening them
during the long maceration.

Writes the entry text deterministically to /output/entry.txt
(or to the path in the OUTPUT environment variable, for local tests).
"""

import os

ENTRY = """Kitchen Libre - Staged-Top Maceration
30.00g bottle, 15% scent. Oils/accords 4.50g: lavender 0.90g, orange blossom 0.60g, mandarin 0.45g, jasmine 0.45g, musk 0.45g, cedarwood 0.45g, blackcurrant 0.30g, petitgrain 0.30g, vanilla 0.30g, ambroxan (ambergris-style) 0.30g. Carrier: 25.50g perfumer's alcohol.
Jar A: base + heart + 0.45g lavender in 20.00g alcohol; seal, dark, 14 days, shake weekly. Jar B: mandarin, blackcurrant, petitgrain + remaining 0.45g lavender in 5.50g alcohol; seal 48h. Pour B into A, rest 7 days in the dark, then bottle. Adding the bright top accord last, after the long maceration, keeps citrus and lavender fresh over the warm base.
Patch-test one drop inside elbow, wait 24h; stop if it stings or reddens. Flammable: keep from flame.
"""


def main() -> None:
    path = os.environ.get("OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
