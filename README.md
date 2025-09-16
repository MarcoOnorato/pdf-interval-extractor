# PDF Interval Extractor - Cyberpunk Edition

![Logo](icon.ico)

**A futuristic cyberpunk-themed Python GUI application to extract specific page intervals from PDF files. Includes neon-style GUI, background music, and full PDF splitting functionality.**

---

## Features

- Extract multiple page intervals from a PDF in one click  
- Progress bar with visual feedback  
- Cyberpunk neon GUI with pink & blue accents  
- Background music (MP3) looping in the GUI  
- Guide section to help users  
- Single `.exe` file distribution (via PyInstaller)  
- Works on Windows (tested)  

---

## Screenshots

![alt text](screen_md.png)

---

## Installation

### Clone the repo:

```bash
git clone https://github.com/username/pdf-interval-extractor.git
cd pdf-interval-extractor
```

### Install required Python packages:

```bash
pip install -r requirements.txt
```

### Use with python

```bash
python split_pdf_gui.py
```

### Use with exe

    just launch the exe in the **executable** folder


## Guide

GUI will open:

1. Click Browse to select a PDF file
2. Enter intervals (e.g., 1-5,6-10,12-15)

    Left number must be ≤ right number
    Intervals separated by commas

3. Choose an output folder
4. Click Extract to generate PDF files
5. The progress bar shows the extraction progress.
6. Background music will play in a loop.

## Create the exe with pyinstaller

To create a standalone executable with PyInstaller:

```bash
pyinstaller --onefile --windowed \
    --icon=icon.ico \
    --add-data "bg_small.png;." \
    --add-data "bg_music.mp3;." \
    split_pdf_gui.py
```

The generated .exe will include the background image, music, and icon.

Place the .exe anywhere; all resources are embedded.

## File structure:
```graphql
pdf-interval-extractor/
│
├─ split_pdf_gui.py        # Main Python GUI script
├─ icon.ico                # Application icon
├─ bg_small.png            # Background image
├─ bg_music.mp3            # Background music
├─ screen_md.png           # Screenshot of the gui
├─ requirements.txt        # Python dependencies
├─ README.md               # This file
└─ executable/             # PyInstaller generated .exe

```

## Notes

The window is fixed size and non-resizable.

All resources (background, music, icon) can be embedded in the .exe for portability.

## Credits

Thanks to **lkoliks** for the song: **Cyberpunk Metaverse Event Background Music** (no copyright according to https://pixabay.com)

## License

MIT License © 2025 Marco Onorato
