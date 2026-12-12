import os

line = "I didn't drop your connection, I just paused to reconsider my life choices as a router in your hallway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)

