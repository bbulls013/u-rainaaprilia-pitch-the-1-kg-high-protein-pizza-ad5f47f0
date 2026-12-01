#!/usr/bin/env python3
"""Deterministic entry writer for the 1 kg high-protein pizza pitch bounty."""
import os

TEXT = (
    "Tonight, bake the 1 kg pizza that eats like a cheat meal and hits like a protein shake. "
    "Dough: 320g flour + 80g Greek yogurt. Top with 180g mozzarella, 170g seasoned chicken "
    "breast, 120g cottage cheese, 100g passata, 30g parmesan. That is about 155g protein in "
    "the whole kilo, about 19g per slice, no powders, no weird crust. Blistered chewy edge, "
    "bright sauce, proper cheese pull. All supermarket, one hot home oven, 12 minutes. "
    "Real pizza, serious protein, zero compromise."
)


def main() -> None:
    data = TEXT.encode("utf-8")
    for target in ("/output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "wb") as fh:
                fh.write(data)
        except OSError:
            continue


if __name__ == "__main__":
    main()
