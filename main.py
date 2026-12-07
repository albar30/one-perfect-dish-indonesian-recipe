#!/usr/bin/env python3
"""One Perfect Dish: Sambal Goreng Tempe Kering (Java).

Writes a single concrete Indonesian recipe to /output/entry.txt.
No network access; pure text output.
"""

import os

RECIPE = """Sambal Goreng Tempe Kering (Java)

The smell hits first: garlic and chillies frying in hot oil, then the dark sweetness of kecap manis. Crisp-edged tempeh, glossy with chilli, sweet, salty, a little smoky — the small dish that empties a pot of rice.

Serves 4 as a side. 300 g tempeh, cut into 1 cm cubes. 5 shallots, thinly sliced. 3 garlic cloves, sliced. 2 red chillies, sliced. 1 tbsp kecap manis. 1 tsp palm sugar. 1/2 tsp salt. 1 tsp tamarind paste. 120 ml oil.

Heat the oil in a wok over medium-high heat. Fry the tempeh in batches until deep golden and crisp at the edges, about 3 minutes per batch; drain. Leave 2 tbsp oil, lower to medium heat, and fry shallots, garlic, and chillies until fragrant and the shallots turn translucent, about 2 minutes. Stir in kecap manis, palm sugar, salt, and tamarind paste until the sauce bubbles and thickens slightly. Return the tempeh, toss over medium heat for 1 minute until every cube is coated and glossy. Serve hot with steamed rice."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)

print(f"Wrote /output/entry.txt ({len(RECIPE.encode('utf-8'))} bytes, "
      f"{len(RECIPE)} characters)")
