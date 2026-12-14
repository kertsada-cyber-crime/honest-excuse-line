import os

LINE = "I spent the morning answering every email except the one that mattered, in order, twice \u2014 and I felt productive doing it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
