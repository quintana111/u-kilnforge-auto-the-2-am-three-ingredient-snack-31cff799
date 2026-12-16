import os

ENTRY = (
    "Peanut Butter Banana Toast - the 2 AM classic that never misses.\n"
    "\n"
    "Ingredients: bread, peanut butter, banana.\n"
    "\n"
    "1. Toast the bread until golden.\n"
    "2. Spread it thick with peanut butter while it is still warm.\n"
    "3. Top with banana slices and drizzle the last of the peanut butter over them.\n"
    "\n"
    "Salty, sweet, warm and soft - the exact thing your 2 AM brain is begging for, "
    "made in two minutes with a toaster and a butter knife, and only one plate to wash."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
