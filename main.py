"""Entrypoint: write the 1 kg high-protein pizza pitch to /output/entry.txt.

Stdlib only. The pitch is a fixed text composed for this competition; the
program enforces the 1-600 character gate before writing.
"""

import os

PITCH = (
    "This 1 kg pizza is built like a meal, not a cheat day. "
    "Knead 250g self-raising flour with 200g Greek yogurt into a dough "
    "that rolls out thin and bakes crisp at 220°C in a home oven. "
    "Tomato passata, 150g mozzarella, 200g sliced chicken breast and a "
    "snowfall of parmesan carry the whole kilo to about 150g of protein "
    "— and it still eats like pizza night: blistered edges, bubbling "
    "cheese, salty chicken. No protein powder, no strange flour, just "
    "shop ingredients and fifteen minutes of work."
)


def main():
    text = PITCH
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-600")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single paragraph")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
