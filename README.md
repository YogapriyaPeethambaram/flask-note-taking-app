# Flask Note Taking App

A small web app for adding notes and listing them on one page. It began as a code refactoring and bug fixing exercise.

## Features

- Add a note with a simple form
- See all notes in a list
- Empty notes are ignored
- Refreshing the page does not add a note twice

## Tools

Python, Flask, HTML

## How to run

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser. Notes are kept in memory and are cleared when the app stops.
