import os

LINE = (
    "2:07 AM: we just paid $847 for a samurai sword display stand. "
    "no sword included. balance: $11.42. I've filed for emotional overdraft protection."
)

def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
