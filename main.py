import os

LINE = (
    "Smash 45g beef thin, sear 60s/side till crisp-edged, salt+pepper; melt American cheese; "
    "soft toasted bun, 1tsp ketchup, ½tsp mustard, diced onion, 2 pickles."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
