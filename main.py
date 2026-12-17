import os

LINE = "Just one more dependency: a cleanup tool to remove unused packages, arriving with 400 transitive friends each holding a note that says 'essential' — node_modules now needs its own postal code."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
