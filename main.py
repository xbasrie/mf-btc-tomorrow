import os

TEXT = "Bitcoin closes tomorrow at $44,500: the $43,886 high is one push away, momentum is flat but not heavy, and weekend flows favour a slow grind up, not a dump."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
