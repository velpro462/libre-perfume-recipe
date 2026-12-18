import os

ENTRY = """Libre-Inspired Kitchen Perfume (one 30 g bottle)
Original inspired-by blend, not the proprietary formula. Use oils/accords sold under these names; weigh on a 0.1 g kitchen scale.
Top: mandarin 0.5 g, blackcurrant 0.3 g, petitgrain 0.2 g, lavender 0.4 g.
Heart: lavender 0.6 g, orange blossom 0.7 g, jasmine 0.5 g.
Base: musk 0.6 g, vanilla 0.5 g, cedar 0.4 g, ambergris accord 0.3 g.
Perfumer's alcohol: 25.0 g.
Mix: Put alcohol in a clean glass bottle, add all oils/accords, cap and swirl 1 minute. Macerate sealed in a dark cupboard 14 days, swirling gently every few days, then funnel into a spray bottle.
Patch test: Dab a little on inner elbow, wait 24 hours, and do not use if it irritates."""

def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    # Formula totals exactly one 30 g bottle (5.0 g oils/accords + 25.0 g alcohol).
    assert abs((0.5 + 0.3 + 0.2 + 0.4 + 0.6 + 0.7 + 0.5
                + 0.6 + 0.5 + 0.4 + 0.3 + 25.0) - 30.0) < 1e-9
    assert "Patch test:" in ENTRY and "14 days" in ENTRY
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in ENTRY, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
