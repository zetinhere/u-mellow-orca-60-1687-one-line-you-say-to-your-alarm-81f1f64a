import os

LINE = "Nine minutes, deal? No shower, toast in the car, traffic takes the blame, and tonight-me is in bed by ten."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
