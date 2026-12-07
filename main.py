import os

ENTRY = "Recalculating... recalculating... okay, new plan: in 200 metres, turn left into whatever that is, and we will both pretend I meant it all along.\n"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
