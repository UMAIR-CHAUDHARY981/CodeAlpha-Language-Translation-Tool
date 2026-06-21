from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

languages = {
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Arabic": "ar",
    "Hindi": "hi",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Russian": "ru"
}


def translate_text():
    try:
        text = source_text.get("1.0", END).strip()

        if not text:
            messagebox.showwarning("Warning", "Please enter text")
            return

        source = languages[source_lang.get()]
        target = languages[target_lang.get()]

        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        result_text.delete("1.0", END)
        result_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def copy_result():
    root.clipboard_clear()
    root.clipboard_append(result_text.get("1.0", END))
    root.update()
    messagebox.showinfo("Copied", "Text copied successfully")


root = Tk()
root.title("CodeAlpha Language Translation Tool")
root.geometry("700x550")

title = Label(
    root,
    text="AI Language Translator",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

Label(root, text="Enter Text").pack()

source_text = Text(root, height=8, width=70)
source_text.pack(pady=5)

frame = Frame(root)
frame.pack(pady=10)

source_lang = StringVar()
target_lang = StringVar()

source_combo = ttk.Combobox(
    frame,
    textvariable=source_lang,
    values=list(languages.keys()),
    width=25
)
source_combo.grid(row=0, column=0, padx=10)

target_combo = ttk.Combobox(
    frame,
    textvariable=target_lang,
    values=list(languages.keys()),
    width=25
)
target_combo.grid(row=0, column=1, padx=10)

source_combo.set("English")
target_combo.set("Urdu")

Button(
    root,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

Label(root, text="Translated Text").pack()

result_text = Text(root, height=8, width=70)
result_text.pack(pady=5)

Button(
    root,
    text="Copy Result",
    command=copy_result,
    bg="blue",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

root.mainloop()