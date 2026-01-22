# Cat Crawler

This project is a Python-based webcrawler that collects images of different cat subspecies (breeds). It uses a virtual environment for dependency management.

## Setup (Windows)

1. Activate the virtual environment:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the crawler:

   ```powershell
   python src\main.py
   ```

## Project Structure

- `src/` — Application code
- `tests/` — Unit tests
- `requirements.txt` — Python dependencies
- `README.md` — This file

## Dependencies
- requests
- beautifulsoup4
- pillow

You can add more breeds or extend the crawler as needed.
