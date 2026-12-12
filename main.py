import os

TEXT = "Your session has expired. Everything you typed is gone. It was good. You'll never write it that well again."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
