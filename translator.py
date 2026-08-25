"""
By Poorvika H R
Language Translation Tool
--------------------------------------------------------------
A desktop GUI app that lets a user type text, pick a source and
target language, and get an instant translation.

Uses the free `deep-translator` library (wraps Google Translate,
no API key required) instead of the paid Google Cloud Translate API,
but the code is written so you can swap in an official API easily
(see the `translate_text_official_api` stub at the bottom).

Run:
    pip install deep-translator pyperclip pyttsx3
    python translator.py


"""
import io
import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Clipboard support
try:
    import pyperclip
    HAS_CLIPBOARD = True
except ImportError:
    HAS_CLIPBOARD = False

# Google Text-to-Speech and audio playback
try:
    from gtts import gTTS
    import pygame
    pygame.mixer.init()
    HAS_TTS = True
except ImportError:
    HAS_TTS = False


LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en", "Hindi": "hi", "Spanish": "es", "French": "fr",
    "German": "de", "Italian": "it", "Portuguese": "pt", "Russian": "ru",
    "Chinese (Simplified)": "zh-CN", "Japanese": "ja", "Korean": "ko",
    "Arabic": "ar", "Bengali": "bn", "Urdu": "ur", "Tamil": "ta",
    "Telugu": "te", "Marathi": "mr", "Gujarati": "gu", "Punjabi": "pa",
    "Turkish": "tr", "Vietnamese": "vi", "Thai": "th", "Dutch": "nl",
    "Greek": "el", "Polish": "pl", "Swedish": "sv", "Indonesian": "id",
}


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Language Translation Tool")
        self.root.geometry("640x500")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(self.root, text="🌐 Language Translation Tool",
                         font=("Segoe UI", 18, "bold"))
        title.pack(pady=10)

        # Input text box
        tk.Label(self.root, text="Enter text:", font=("Segoe UI", 11)).pack(anchor="w", padx=20)
        self.input_box = tk.Text(self.root, height=6, width=70, wrap="word")
        self.input_box.pack(padx=20, pady=5)

        # Language selectors
        lang_frame = tk.Frame(self.root)
        lang_frame.pack(pady=10)

        tk.Label(lang_frame, text="From:").grid(row=0, column=0, padx=5)
        self.src_lang = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys()), width=20, state="readonly")
        self.src_lang.current(0)  # Auto Detect
        self.src_lang.grid(row=0, column=1, padx=5)

        tk.Label(lang_frame, text="To:").grid(row=0, column=2, padx=5)
        self.tgt_lang = ttk.Combobox(lang_frame, values=list(LANGUAGES.keys())[1:], width=20, state="readonly")
        self.tgt_lang.current(0)  # English
        self.tgt_lang.grid(row=0, column=3, padx=5)

        # Translate button
        translate_btn = tk.Button(self.root, text="Translate ➜", font=("Segoe UI", 11, "bold"),
                                  bg="#4CAF50", fg="white", command=self.translate)
        translate_btn.pack(pady=10)

        # Output box
        tk.Label(self.root, text="Translation:", font=("Segoe UI", 11)).pack(anchor="w", padx=20)
        self.output_box = tk.Text(self.root, height=6, width=70, wrap="word", bg="#f4f4f4")
        self.output_box.pack(padx=20, pady=5)

        # Extra buttons
        extra_frame = tk.Frame(self.root)
        extra_frame.pack(pady=5)

        copy_btn = tk.Button(extra_frame, text="📋 Copy", command=self.copy_output)
        copy_btn.grid(row=0, column=0, padx=10)

        speak_btn = tk.Button(extra_frame, text="🔊 Speak", command=self.speak_output)
        speak_btn.grid(row=0, column=1, padx=10)

    def translate(self):
        text = self.input_box.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Empty input", "Please type some text to translate.")
            return

        src_code = LANGUAGES[self.src_lang.get()]
        tgt_code = LANGUAGES[self.tgt_lang.get()]

        try:
            translated = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert(tk.END, translated)
        except Exception as e:
            messagebox.showerror(
                "Translation failed",
                f"Error: {e}\n\nTip: Try updating deep-translator:\npip install --upgrade deep-translator"
            )

    def copy_output(self):
        text = self.output_box.get("1.0", tk.END).strip()
        if not text:
            return
        if HAS_CLIPBOARD:
            pyperclip.copy(text)
            messagebox.showinfo("Copied", "Translation copied to clipboard!")
        else:
            messagebox.showwarning("Missing package", "Install pyperclip: pip install pyperclip")

    def speak_output(self):
        text = self.output_box.get("1.0", tk.END).strip()
        if not text:
            return
        if not HAS_TTS:
            messagebox.showwarning("Missing packages", "Install gTTS and pygame:\npip install gTTS pygame")
            return

        tgt_code = LANGUAGES[self.tgt_lang.get()]
        # gTTS uses standard 2-letter codes like 'zh-cn' for simplified Chinese
        lang_code = tgt_code.lower()

        try:
            # Generate speech audio directly in memory without creating temporary disk files
            fp = io.BytesIO()
            tts = gTTS(text=text, lang=lang_code, slow=False)
            tts.write_to_fp(fp)
            fp.seek(0)

            pygame.mixer.music.load(fp)
            pygame.mixer.music.play()
        except Exception as e:
            messagebox.showerror("TTS Error", f"Could not play audio for '{self.tgt_lang.get()}': {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()
