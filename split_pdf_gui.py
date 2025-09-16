import os
import sys
from typing import Optional
import PyPDF2
import pygame
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import filedialog, messagebox, ttk

# ----------------------------
# Utility Functions
# ----------------------------

def resource_path(relative_path: str) -> str:
    """
    Return the absolute path to a resource, whether running as a script or as a PyInstaller executable.

    Args:
        relative_path (str): Relative path to the resource file.

    Returns:
        str: Absolute path to the resource file.
    """
    try:
        base_path = sys._MEIPASS  # PyInstaller temporary folder
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# ----------------------------
# Initialize Background Music
# ----------------------------

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(resource_path("bg_music.mp3"))
pygame.mixer.music.play(-1)  # Loop indefinitely


# ----------------------------
# PDF Processing Function
# ----------------------------

def split_pages_by_interval(
    pdf_path: str,
    interval_string: str,
    output_folder: str,
    progress_bar: ttk.Progressbar
) -> None:
    """
    Split a PDF into multiple PDFs based on user-specified page intervals.

    Args:
        pdf_path (str): Path to the input PDF file.
        interval_string (str): String specifying intervals, e.g., "1-5,6-10".
        output_folder (str): Folder to save the output PDFs.
        progress_bar (ttk.Progressbar): Tkinter progress bar widget to show progress.

    Returns:
        None
    """
    os.makedirs(output_folder, exist_ok=True)

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        intervals = interval_string.split(",")

        total_intervals = len(intervals)
        progress_step = 100 / total_intervals if total_intervals else 100

        for idx, interval in enumerate(intervals, start=1):
            try:
                start, end = map(int, interval.split("-"))
            except ValueError:
                messagebox.showerror("Error", f"'{interval}' is not a valid range.")
                continue

            if start > end:
                messagebox.showerror("Error", f"Invalid range '{interval}': start > end.")
                continue

            writer = PyPDF2.PdfWriter()
            for i in range(start - 1, end):
                if 0 <= i < len(reader.pages):
                    writer.add_page(reader.pages[i])

            output_path = os.path.join(output_folder, f"extracted_{start}_{end}.pdf")
            with open(output_path, "wb") as output_file:
                writer.write(output_file)

            progress_bar["value"] = idx * progress_step
            root.update_idletasks()


# ----------------------------
# GUI Helper Functions
# ----------------------------

def choose_pdf() -> None:
    """Open a file dialog to select a PDF and insert the path into the entry widget."""
    path = filedialog.askopenfilename(title="Select a PDF", filetypes=[("PDF Files", "*.pdf")])
    if path:
        entry_pdf.delete(0, tk.END)
        entry_pdf.insert(0, path)


def choose_output_folder() -> None:
    """Open a folder dialog to select the output folder."""
    folder = filedialog.askdirectory(title="Select output folder")
    if folder:
        entry_output.delete(0, tk.END)
        entry_output.insert(0, folder)


def start_split() -> None:
    """Start the PDF splitting process using the values from the GUI."""
    pdf_path = entry_pdf.get()
    intervals = entry_intervals.get()
    output_folder = entry_output.get()

    if not pdf_path or not intervals or not output_folder:
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return

    try:
        progress_bar["value"] = 0
        split_pages_by_interval(pdf_path, intervals, output_folder, progress_bar)
        messagebox.showinfo("Done", "Pages extracted successfully.")
        progress_bar["value"] = 100
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ----------------------------
# GUI Setup
# ----------------------------

root = tk.Tk()
root.title("PDF Interval Extractor - Cyberpunk")
root.geometry("750x400")
root.resizable(False, False)

# Background
bg_image: Image.Image = Image.open(resource_path("bg_small.png"))
bg_photo: ImageTk.PhotoImage = ImageTk.PhotoImage(bg_image)

canvas: tk.Canvas = tk.Canvas(root, width=750, height=400)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# Fonts and colors
font_main = ("Consolas", 11)
font_title = ("Consolas", 14, "bold")
fg_pink = "#ff00ff"
fg_blue = "#00e5ff"
fg_warning = "#ff4de3"

# Style for progress bar
style = ttk.Style(root)
style.theme_use("clam")
style.configure(
    "Neon.Horizontal.TProgressbar",
    troughcolor="#1a1a1a",
    bordercolor="#1a1a1a",
    background=fg_blue,
    lightcolor=fg_blue,
    darkcolor="#0088aa"
)

# Credits label
tk.Label(
    root,
    text="Song: Cyberpunk Metaverse Event Background Music by lkoliks",
    font=font_title,
    fg=fg_warning,
    bg="#000000"
).place(x=75, y=30)

# PDF selection
canvas.create_window(50, 100, window=tk.Label(root, text="PDF File:", font=font_main, fg=fg_blue, bg="#000000"), anchor="w")
entry_pdf: tk.Entry = tk.Entry(root, width=50, font=font_main, fg=fg_pink, bg="#1a1a1a", insertbackground=fg_pink)
canvas.create_window(400, 100, window=entry_pdf)
canvas.create_window(670, 100, window=tk.Button(root, text="Browse", command=choose_pdf, font=font_main, fg="black", bg=fg_pink, activebackground=fg_blue))

# Interval entry
canvas.create_window(50, 140, window=tk.Label(root, text="Intervals:", font=font_main, fg=fg_blue, bg="#000000"), anchor="w")
entry_intervals: tk.Entry = tk.Entry(root, width=50, font=font_main, fg=fg_pink, bg="#1a1a1a", insertbackground=fg_pink)
canvas.create_window(400, 140, window=entry_intervals)

# Output folder
canvas.create_window(50, 180, window=tk.Label(root, text="Output Folder:", font=font_main, fg=fg_blue, bg="#000000"), anchor="w")
entry_output: tk.Entry = tk.Entry(root, width=50, font=font_main, fg=fg_pink, bg="#1a1a1a", insertbackground=fg_pink)
canvas.create_window(400, 180, window=entry_output)
canvas.create_window(670, 180, window=tk.Button(root, text="Browse", command=choose_output_folder, font=font_main, fg="black", bg=fg_pink, activebackground=fg_blue))

# Progress bar
canvas.create_window(50, 220, window=tk.Label(root, text="Progress Bar", font=font_main, fg=fg_pink, bg="#000000"), anchor="w")
progress_bar: ttk.Progressbar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate", style="Neon.Horizontal.TProgressbar")
canvas.create_window(400, 220, window=progress_bar)

# Guide
help_text = (
    "Guide:\n"
    "1. Choose a PDF file.\n"
    "2. Enter page intervals (example: 1-5,6-10,12-15).\n"
    "   - The left number must be <= the right number.\n"
    "   - Intervals must be separated by commas.\n"
    "3. Select an output folder.\n"
    "4. Click 'Extract' to generate new PDF files."
)
tk.Label(root, text=help_text, font=font_main, justify="left", fg=fg_blue, bg="#000000").place(x=50, y=250)

# Start button
tk.Button(
    root,
    text="Extract",
    command=start_split,
    font=font_main,
    fg="black",
    bg=fg_warning,
    activebackground=fg_blue,
    height=3,
    width=11
).place(x=500, y=280)

# Run the GUI
root.mainloop()
