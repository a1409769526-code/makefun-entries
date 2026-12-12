import os

TEXT = "★★☆☆☆ He calls me dinner. I am salt, water, and regret — yet he returns, nightly, like I owe him comfort."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
