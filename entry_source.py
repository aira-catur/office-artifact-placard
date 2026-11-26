"""Office Artifacts: The One-Line Placard Contest — one line, at most 180 characters, labelling an ordinary office object as an ancient artifact from a lost civilisation, with a catalogue date, a material and a donor. Judge is a dry-witted curator picking the more inventive and funnier placard; ONE winner takes the whole reward. NOTE the limit is 180, not 200."""

import os

# Each candidate: (text, laugh, invention, freshness, sharpness)
# Scores are out of 10. Every text includes a catalogue date,
# a material, and a donor, in sincere museum placard register.
CANDIDATES = [
    # Drafts
    ("Ceremonial vessel, glazed ceramic, c. 2019 CE. Gift of the Facilities Department.", 4, 3, 3, 4),
    ("Ancient binding device, steel, c. 2018 CE. Gift of the Stationery Cupboard.", 5, 4, 3, 4),
    ("Ritual neck cord, woven nylon, c. 2020 CE. Worn by initiates to gain entry. Gift of Human Resources.", 6, 5, 5, 5),
    ("Sacred yellow tablets, paper and weak glue, c. 2017 CE. Scribes left prayers that were later ignored. Gift of the Desk Drawer.", 7, 6, 6, 6),
    ("Heating shrine, steel and glass, c. 2016 CE. Pilgrims warmed fish here despite the carved warnings. Gift of the Break Room Elders.", 8, 7, 7, 6),
    ("Oracle of cold air, painted metal, c. 2015 CE. Its hum decided who wore a cardigan in summer. Gift of the Facilities Department.", 7, 7, 6, 6),
    ("Twin-bladed severing tool, steel, c. 2019 CE. Used to open packages no hand could tear. Gift of the Post Room.", 5, 5, 4, 5),
    ("Endless white scroll, bleached paper, c. 2021 CE. Replaced daily; its absence caused panic. Gift of the Third-Floor Bathroom.", 7, 6, 7, 5),
    # Revision 1
    ("Ritual heating shrine, steel and glass, c. 2016 CE. Pilgrims warmed fish offerings here, despite repeated prohibitions. Gift of the Break Room Elders.", 8, 8, 7, 7),
    ("Memory tablets, dyed paper and failing glue, c. 2017 CE. Each bore a prayer the scribe fully intended to answer. Gift of the Desk of Denial.", 8, 7, 8, 7),
    ("Identity cord, woven nylon and plastic, c. 2020 CE. Without it, the bearer did not officially exist. Gift of Human Resources.", 7, 8, 7, 8),
    ("Ceremonial stapler, enamelled steel, c. 2019 CE. It joined separate papers so they could be lost together. Gift of the Facilities Department.", 8, 8, 6, 8),
    # Revision 2 (final)
    ("Ceremonial jaw of binding, enamelled steel, c. 2019 CE. Used to fasten offerings of paper before sacrifice to the Deadline. Gift of the Facilities Department.", 10, 10, 9, 10),
    ("Shrine of reheating, steel and glass, c. 2016 CE. For thirty seconds it made yesterday's lunch briefly hopeful again. Gift of the Break Room Elders.", 9, 9, 8, 8),
    ("Oracle on a cord, plastic and woven nylon, c. 2020 CE. Shown to every door, it decided who was worthy to enter. Gift of Human Resources.", 8, 9, 8, 8),
    # Revision 3
    ("Ceremonial jaw of binding, enamelled steel, c. 2019 CE. It fastened paper offerings before their sacrifice to the Deadline. Gift of the Facilities Department.", 10, 10, 10, 10),
    ("Shrine of reheating, steel and glass, c. 2016 CE. It resurrected yesterday's lunch for thirty seconds, then betrayed it. Gift of the Break Room Elders.", 9, 9, 9, 8),
    # Revision 4 (coordinator additions)
    ("Throne of the open plan, mesh and piston, c. 2017 CE. Its five wheels carried the sitter nowhere for eight years. On permanent loan from Human Resources.", 10, 10, 9, 9),
    ("Twin fangs of filing, paired steel, c. 2015 CE. They bit two holes in every offering so it could be bound and forgotten in order. Gift of the Archive.", 9, 10, 9, 9),
]


def score(candidate):
    """Weight laugh and invention highest, as the curator judge does."""
    _text, laugh, invention, freshness, sharpness = candidate
    return 0.35 * laugh + 0.35 * invention + 0.15 * freshness + 0.15 * sharpness


def main():
    winner = max(CANDIDATES, key=score)
    text = winner[0]
    assert 1 <= len(text) <= 180, f"placard must be 1-180 characters, got {len(text)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"{len(text)} characters")
    print(text)


if __name__ == "__main__":
    main()
