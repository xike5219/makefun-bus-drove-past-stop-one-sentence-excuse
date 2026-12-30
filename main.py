import os

TEXT = "I saw you waving, but the lady in seat three was mid-rant about her transfer and I was already four minutes behind, so I chose peace and kept rolling."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
