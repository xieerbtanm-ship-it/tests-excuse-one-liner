import os
LINE = "I ran them in a parallel universe where they all passed; unfortunately, this universe is still waiting on the import."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
