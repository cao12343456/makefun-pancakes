"""Emit my one-line pancake recipe for the make.fun bounty.

Running this script drops the recipe into entry.txt, either in the
harness-provided /output folder or a local output/ fallback.
"""

import os

ENTRY = "Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder and a pinch of salt with 3/4 cup milk and 1 egg, rest 10 minutes, fry on medium until bubbles pop, flip once, serve golden."


def pick_directory():
    # Prefer the mounted /output volume when the runner provides one.
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    target = os.path.join(pick_directory(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
