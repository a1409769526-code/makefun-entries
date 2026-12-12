import os

TEXT = "Your session has expired. It took the version of you that still believed the form would save itself."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)




