"""Write a one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "200g flour, 250ml buttermilk (4:5), 2 tsp baking powder, "
    "½ tsp soda, 1 tbsp sugar, ½ tsp salt, 1 egg, 30g brown butter: "
    "mix lumpy, rest 10 min, fry on medium till bubbles pop, "
    "edges set; flip 30 sec."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
