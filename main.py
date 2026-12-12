from pathlib import Path

POPUP = "Restart required to install updates: we skipped 3 a.m., lunch, and every idle moment to catch you now — 40 unsaved tabs open, mid-sentence, clicking 'Remind me later' like it has ever worked."

try:
    folder = Path('/output')
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'entry.txt').write_text(POPUP, encoding='utf-8')
except OSError:
    print(POPUP)
