import os

LINE = "Restart required to install updates: we skipped 3 a.m., lunch, and every idle moment to catch you now — 40 unsaved tabs open, mid-sentence, clicking 'Remind me later' like it has ever worked."

def main():
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(LINE)
    except OSError:
        print(LINE)

if __name__ == "__main__":
    main()
