"""Entry for 'Baccarat Rouge 540: Write the Home Recipe'.

Writes the approved home-blend recipe to entry.txt in OUTPUT_DIR.
The recipe is 965 characters long.
"""

import os
from pathlib import Path

TEXT = "BR540 Home Blend — inspired-by, not the commercial formula. Makes 10 ml at 20%.\nConcentrate 2.0 ml (20 drops = 1 ml), base first: ambroxan 10% 8 drops, amberwood 6, ambergris accord 4, fir balsam 50% 3, cedar 4, oakmoss 10% 2, ethyl maltol 10% 6, jasmine 10% 4, saffron tincture 1% 3 last — saffron last keeps its leathery edge from drowning in the amber. Rest 48 h. Add 8.0 ml perfumer's alcohol; check: 2.0 ml concentrate + 8.0 ml alcohol = 10.0 ml at 20%. Macerate 4 weeks dark, shaking daily week one.\nRead the bottle before you wear it: day 7 too sharp — wait, the saffron still bites; day 14 too sweet — next batch cut ethyl maltol by 2 drops and add 2 ambroxan; cloudy — chill 1 h and coffee-filter it; flat at week 4 — add 1 drop saffron tincture and rest 3 more days. Settled when the sugar has sunk into the wood and the scent holds 6 hours on a blotter. Patch-test 24 h. Wear 2 sprays, pulse points, never rub. Store cool, dark, upright, away from flame."

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
