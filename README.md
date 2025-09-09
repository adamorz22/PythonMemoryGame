# MemoryAEI (Python, PyQt6)

A simple **pairs/memory** game written in **Python + PyQt6**.  
Match all 6 pairs (12 cards total) as fast as possible and with as few mistakes as you can.  
The UI labels are in Polish (e.g., *Czas*, *Błędy*, *Najlepszy czas*).

[<img src="img/screen.PNG" width="400"/>](img/screen.PNG)

## Features
- 4×3 grid (12 cards, **6 pairs**)
- Live timer (updates every 0.1 s)
- Mistake counter (*Błędy*)
- **Records saved** between runs:
  - `best_time.txt` – best completion time
  - `least_errors.txt` – least number of mistakes
- **Restart** button to reshuffle and start over

## Requirements
- Python **3.9+**
- `PyQt6`

## Project structure
```
├─ main.py
├─ pics/
│  ├─ 1.png
│  ├─ 2.png
│  ├─ 3.png
│  ├─ 4.png
│  ├─ 5.png
│  └─ 6.png
├─ best_time.txt        # created on first run (optional)
└─ least_errors.txt     # created on first run (optional)
```
### How to play
1. Click two faced-down cards to reveal them.
2. If they match, they stay revealed; otherwise they flip back after ~0.5 s and your mistake counter increases.
3. Finish when all pairs are revealed. Your time and mistakes are shown, and any new records are saved.