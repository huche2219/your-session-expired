import os

LINE = "Your session has expired \u2014 like your patience, your unsaved work, and the part of you that still believed this website respected your time."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
