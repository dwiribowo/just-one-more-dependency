import os

# One line, under the 200-character gate; surprise word last.
LINE = "Just one more dependency: a cleanup tool to remove unused packages, arriving with 400 transitive friends, each holding a note that says 'essential' — node_modules now needs its own postal code."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
