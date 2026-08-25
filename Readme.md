# pvk_LanguageTranslator

**Language Translation Tool** 

A desktop GUI app (Tkinter) that translates text between languages using the
Google Translate engine, with optional copy-to-clipboard and text-to-speech.

## Features
- Dropdown selectors for source & target language (with Auto-Detect)
- Multi-line text input and output boxes
- One-click translate button
- Copy button (clipboard)
- Text-to-speech playback of the translated text

## Step-by-step: how to run it

1. **Install Python 3.8+** if you don't have it: https://www.python.org/downloads/

2. **Create a project folder and add `translator.py`** (already included here).

3. **Install dependencies:**
   ```bash
   pip install deep-translator pyperclip pyttsx3
   pip install --upgrade deep-translator gTTS pygame
   ```

4. **Run the app:**
   ```bash
   python translator.py
   ```

5. **Use it:**
   - Type/paste text into the "Enter text" box.
   - Choose the source language (or leave "Auto Detect").
   - Choose the target language.
   - Click **Translate ➜**.
   - Use **📋 Copy** or **🔊 Speak** if you want.


`deep-translator` is free and requires no key, which is perfect for a student project.

## Folder structure
```
CodeAlpha_LanguageTranslator/
├── translator.py
└── README.md
```
