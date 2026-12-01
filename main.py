LINE = "I ran Friday's backup at 4:55: it copied the empty folder, verified the empty folder, and deleted the original to save space. Restore opens Monday."
print(LINE)
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
