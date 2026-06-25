import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from faster_whisper import WhisperModel

# -----------------------------
# Appearance
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Window
# -----------------------------

app = ctk.CTk()
app.title("Speech To Text")
app.geometry("900x650")
app.resizable(False, False)

selected_file = None
model = None

# -----------------------------
# Choose Audio
# -----------------------------

def choose_audio():
    global selected_file

    file = filedialog.askopenfilename(
        title="Choose Audio or Video",
        filetypes=[
        (
        "Audio & Video Files",
        "*.mp3 *.wav *.m4a *.flac *.aac *.ogg *.opus "
        "*.mp4 *.mkv *.mov *.avi *.wmv *.webm *.mpeg *.mpg *.m4v"
        ),
        ("All Files", "*.*")
    ]
    )

    if file:
        selected_file = file
        file_label.configure(text=file)


# -----------------------------
# Convert
# -----------------------------

def convert():

    global model

    if selected_file is None:
        messagebox.showwarning("No File", "Please choose an audio file.")
        return

    convert_button.configure(state="disabled", text="Converting...")
    status_label.configure(text="Loading model...")

    textbox.delete("1.0", "end")

    def worker():

        global model

        try:

            if model is None:

                model = WhisperModel(
                    "small",
                    device="cuda",
                    compute_type="float16"
                )

            status_label.configure(text="Transcribing...")

            segments, info = model.transcribe(selected_file)

            text = ""

            for segment in segments:
                text += segment.text + "\n"

            textbox.insert("1.0", text)

            status_label.configure(
                text=f"Done! Detected Language: {info.language}"
            )

        except Exception as e:

            messagebox.showerror("Error", str(e))
            status_label.configure(text="Error")

        convert_button.configure(
            state="normal",
            text="Convert"
        )

    threading.Thread(target=worker, daemon=True).start()


# -----------------------------
# Copy
# -----------------------------

def copy_text():

    text = textbox.get("1.0", "end").strip()

    if text == "":
        return

    app.clipboard_clear()
    app.clipboard_append(text)

    copy_button.configure(text="Copied!")

    app.after(
        1500,
        lambda: copy_button.configure(text="Copy Text")
    )


# -----------------------------
# UI
# -----------------------------

title = ctk.CTkLabel(
    app,
    text="Speech To Text",
    font=("Segoe UI", 30, "bold")
)

title.pack(pady=20)

choose_button = ctk.CTkButton(
    app,
    text="Choose Audio",
    width=220,
    height=40,
    command=choose_audio
)

choose_button.pack()

file_label = ctk.CTkLabel(
    app,
    text="No file selected",
    wraplength=850
)

file_label.pack(pady=10)

convert_button = ctk.CTkButton(
    app,
    text="Convert",
    width=220,
    height=40,
    command=convert
)

convert_button.pack(pady=10)

status_label = ctk.CTkLabel(
    app,
    text="Ready"
)

status_label.pack()

textbox = ctk.CTkTextbox(
    app,
    width=820,
    height=350,
    font=("Consolas", 15)
)

textbox.pack(pady=20)

copy_button = ctk.CTkButton(
    app,
    text="Copy Text",
    width=220,
    height=40,
    command=copy_text
)

copy_button.pack()

app.mainloop()