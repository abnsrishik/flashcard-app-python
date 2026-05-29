# Flashy — Flashcard Learning App

A general-purpose flashcard app built with Python, Tkinter, and Pandas.
Load any two-column CSV — languages, capitals, formulas, definitions — and turn it into an interactive flashcard deck. Progress saves automatically so you never repeat what you already know.

## How It Works

- Front of card shows column 1 value
- Card auto-flips after 3 seconds to reveal column 2 value
- ✅ Known → removes card from deck, saves progress to CSV
- ❌ Unknown → next random card
- Progress persists — app resumes from remaining cards on relaunch

## Any Data, Any Subject

The app reads column headers dynamically from your CSV — no hardcoded subject names. Drop in any two-column dataset and start learning.

| Use Case | Column 1 | Column 2 |
|---|---|---|
| Language learning | Hindi | English |
| Geography | Country | Capital |
| Science | Element | Symbol |
| History | Event | Year |
| Custom vocab | Term | Definition |

## CSV Format

Two columns, any header names. Example:

```
Hindi,English
नमस्ते,Hello
धन्यवाद,Thank You
पानी,Water
```

## How to Run

```bash
git clone https://github.com/abnsrishik/flashcard-app-python
cd flashcard-app-python
pip install pandas
python main.py
```

## Project Structure

```
flashcard-app-python/
├── main.py
├── data/
│   ├── hindi_words.csv            # sample dataset (included)
│   └── [auto] words_to_learn.csv  # generated on first run, tracks progress
└── images/
    ├── card_front.png
    ├── card_back.png
    ├── right.png
    └── wrong.png
```

## Requirements

- Python 3.x
- pandas (`pip install pandas`)
- tkinter (included with standard Python)

## What I Learned

- Tkinter GUI — Canvas, Button, PhotoImage, grid layout
- Pandas — read_csv, to_dict, DataFrame, to_csv
- Dynamic column header reading from any CSV structure
- Persistent progress tracking via CSV (survives app close)
- `window.after()` for timed auto-flip events
- Try/except fallback for first-run vs returning user
