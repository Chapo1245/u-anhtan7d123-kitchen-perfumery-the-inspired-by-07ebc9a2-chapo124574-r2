import os

ENTRY = """Kitchen Santal: 10.00 g concentrate (0.01 g scale)
TOP: cardamom EO 0.35 g; violet leaf abs. 10% in DPG 0.25 g; bergamot FCF 0.10 g.
HEART: alpha-isomethyl ionone 1.10 g; Hedione 1.20 g; orris butter 15% irones 0.30 g.
BASE: Australian sandalwood EO 2.20 g; Iso E Super 1.80 g; Virginia cedarwood 0.90 g; ambroxan 10% in DPG 0.70 g; Galaxolide 50% 0.80 g; leather accord (isobutyl quinoline 1%) 0.30 g. Total 10.00 g.
Mix base, heart, top in amber glass; swirl 2 min, no heat. Macerate 7 days dark/cool, shake daily. Dilute 1.80 g + 8.20 g perfumer's alcohol (18% EdP); rest 14 days, shake alternate days; chill 2 h, filter if hazy, bottle.
Opens cracked green cardamom over violet leaf, turns powdery iris, dries to creamy sandalwood, cedar pencil shavings, worn leather jacket, clean musk.
Patch test: spray inside elbow, wait 24-48 h; stop if itching/redness. Avoid eyes/broken skin; flammable, keep from children/flame. Pre-dilutions keep potent notes trace-level; FCF bergamot avoids sun risk.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
