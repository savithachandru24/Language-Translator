import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip
from gtts import gTTS
import pygame
import tempfile
import os

pygame.mixer.init()
def copy_text():
    text = output_text.get("1.0", tk.END).strip()

    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Copied", "Translated text copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No translated text to copy.")
  
def speak_text():
    text = output_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "No translated text to speak.")
        return

    try:
        # Create temporary MP3
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            filename = fp.name
        tts = gTTS(text=text, lang=languages[target_lang.get()])
        tts.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            root.update()

        pygame.mixer.music.unload()
        os.remove(filename)

    except Exception as e:
        messagebox.showerror("Speech Error", str(e))      
# ---------------------- Translation Function ----------------------
def translate():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    src = languages[source_lang.get()]
    tgt = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(source=src, target=tgt).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------------- Main Window ----------------------
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("700x550")
root.configure(bg="#f2f2f2")

# Heading
heading = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
)
heading.pack(pady=20)

# Language Dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja"
}

# Dropdown Frame
frame = tk.Frame(root, bg="#f2f2f2")
frame.pack(pady=10)

# Source Language
source_lang = ttk.Combobox(frame, values=list(languages.keys()), width=20)
source_lang.current(0)
source_lang.grid(row=0, column=0, padx=10)

# Target Language
target_lang = ttk.Combobox(frame, values=list(languages.keys()), width=20)
target_lang.current(1)
target_lang.grid(row=0, column=1, padx=10)

# Input Label
input_label = tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 12),
    bg="#f2f2f2"
)
input_label.pack()

# Input Text Box
input_text = tk.Text(root, height=8, width=70)
input_text.pack(pady=10)

# Translate Button
translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate,
    bg="green",
    fg="white",
    font=("Arial", 12)
)
translate_btn.pack(pady=10)

# Output Label
output_label = tk.Label(
    root,
    text="Translated Text",
    font=("Arial", 12),
    bg="#f2f2f2"
)
output_label.pack()

# Output Text Box
output_text = tk.Text(root, height=8, width=70)
output_text.pack(pady=10)

button_frame = tk.Frame(root, bg="#f2f2f2")
button_frame.pack(pady=10)

copy_button = tk.Button(
    button_frame,
    text="Copy",
    command=copy_text,
    bg="blue",
    fg="white"
)
copy_button.grid(row=0, column=0, padx=10)

speak_button = tk.Button(
    button_frame,
    text="Speak",
    command=speak_text,
    bg="orange",
    fg="white"
)
speak_button.grid(row=0, column=1, padx=10)

# Run Application
root.mainloop()