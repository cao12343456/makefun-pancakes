import os

ENTRY = 'Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder and a pinch of salt with 3/4 cup milk and 1 egg, rest 10 minutes, fry on medium until bubbles pop, flip once, serve golden.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
