import os

TEXT = "Restart required. Not because it will help — because we've both been avoiding this moment, and now it's here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
