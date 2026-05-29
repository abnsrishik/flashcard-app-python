# Flashy — Language Flashcard App

A Tkinter-based flashcard app for learning languages.
Built with Python, Tkinter, and Pandas.
Currently loaded with Hindi → English vocabulary.

## Features

- Flash card flips automatically after 3 seconds
- ✅ Mark as known — removes word from deck, saves progress
- ❌ Mark as unknown — next random card
- **Persistent progress** — resumes from remaining words on relaunch
- Swap any CSV to learn a different language

## How to Run

```bash
git clone https://github.com/abnsrishik/flashcard-app-python
cd flashcard-app-python
pip install pandas
python main.py
```

## Project Structure
flashcard-app-python/
├── main.py
├── data/
│   ├── hindi_words.csv        # original word bank
│   └── Hindi words_to_learn.csv  # auto-generated, tracks remaining words
└── images/
├── card_front.png
├── card_back.png
├── right.png
└── wrong.png

## What I Learned

- Tkinter GUI — Canvas, Button, PhotoImage, grid layout
- Pandas — read_csv, to_dict, DataFrame, to_csv
- Persistent state via CSV (progress survives app close)
- `window.after()` for timed events
- Try/except for file handling fallback
