import os

TEXT = """Citrus-Last Mademoiselle (inspired-by, 10ml spray)
You need: 10ml glass spray bottle, droppers, 8.5ml perfumer's alcohol (or 190-proof vodka), oils below (fragrance oils ok for lychee/musk).
My twist: build base-first, citrus last, so sparkle stays on top, not buried in patchouli.
1) BASE in bottle: patchouli 2 drops, vetiver 1, vanilla 3, white musk 2. Roll gently.
2) HEART: May rose 5, jasmine 4, lychee 3. Roll again; it should smell like rose jam.
3) TOP: Sicilian orange 6, bergamot FCF (sun-safe) 4 (30 drops total).
4) Add alcohol, cap, shake 20 seconds, label/date it. Rest dark 48 hours, shaking daily; wear from day 3.
Patch-test; stop if irritated. Keep off broken skin, away from eyes/flame. Too earthy? Next batch patchouli 1, orange 8. Too sharp? Vanilla 4, bergamot 3.
"""

path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
