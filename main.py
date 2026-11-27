#!/usr/bin/env python3
"""news-image-20261126 entry for account b99 (layout V95).

The entry image is entry.png beside this file. This program copies it to
the grader output directory. Standard library only: no PIL, no numpy,
no network, no other dependency. The image is rendered at build time by
gen.py (Pillow) and committed to the repo as entry.png.

Run locally the way the grader does:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Then out/entry.png must be byte-identical to entry.png beside this file.

Entry summary (layout V95, "THE WORLD IN ONE PAGE"):
  - Masthead + two-line DATE CHECK (COP31 22 Nov, Shenzhou-24 25 Nov,
    Cairo tanker 31 dead 25 Nov, Cartagena hostages 25 Nov, and more are
    explicitly NOT 26 November news).
  - Hero 1: Macy's 100th Thanksgiving Parade postponed, first weather
    delay ever; gusts 60 mph; rescheduled Sat 28 Nov 08:30 ET.
  - Hero 2: Hormuz, IRGC claims 2 tankers hit by mines [CL]; supertanker
    with 2M barrels; UKMTO-confirmed blast 50 nm west of Dubai.
  - Hero 3: Trump tariffs, global markets rebound; 14 partners, China 20%,
    EU 15%, Indonesia 18%; STOXX +1.6%, MSCI +0.4%.
  - 10 cards (Gaza, Kyiv, Bogor, Netanyahu, Kim, SpaceX Starmind, UK
    migration, Russia budget, Bangkok oil depot, Germany synagogue plot),
    a world-map strip with 11 labelled story dots, 37 ALSO items in
    3 columns, a timeline strip and a sources footer.
  - Every card and ALSO item carries a literal tag: [C] confirmed,
    [R] reported, [CL] claim. Total: 50 stories, 10+ regions.

The image is rendered at build time by gen.py (Pillow) and committed to
the repo as entry.png; this file only copies it, so the grader never
needs Pillow, numpy, or the network.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("error: entry.png missing beside main.py", file=sys.stderr)
        return 1
    if os.path.abspath(src) == os.path.abspath(dst):
        # Grader pointed MAKEFUN_OUTPUT_DIR at the repo itself.
        print("entry.png already in place")
        return 0
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print("copied entry.png to " + dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
