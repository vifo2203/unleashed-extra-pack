import tkinter as tk
from tkinter import ttk

class EbookGeneratorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("E-Book Generator")
        self.geometry("500x300")

        # Main frame
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill="both", expand=True)

        # --- Widgets ---

        # Title
        ttk.Label(main_frame, text="Titel:", font=("Helvetica", 10)).grid(row=0, column=0, sticky="w", pady=5)
        self.title_entry = ttk.Entry(main_frame, width=50)
        self.title_entry.grid(row=0, column=1, sticky="ew")

        # Author
        ttk.Label(main_frame, text="Autor:", font=("Helvetica", 10)).grid(row=1, column=0, sticky="w", pady=5)
        self.author_entry = ttk.Entry(main_frame, width=50)
        self.author_entry.grid(row=1, column=1, sticky="ew")

        # Content File
        ttk.Label(main_frame, text="Inhaltsdatei:", font=("Helvetica", 10)).grid(row=2, column=0, sticky="w", pady=5)
        self.content_file_label = ttk.Label(main_frame, text="Bitte auswählen...", foreground="gray")
        self.content_file_label.grid(row=2, column=1, sticky="w")

        self.content_file_button = ttk.Button(main_frame, text="Durchsuchen...", command=self.select_content_file)
        self.content_file_button.grid(row=2, column=2, padx=5)

        # Cover Image
        ttk.Label(main_frame, text="Coverbild:", font=("Helvetica", 10)).grid(row=3, column=0, sticky="w", pady=5)
        self.cover_image_label = ttk.Label(main_frame, text="Bitte auswählen...", foreground="gray", wraplength=300)
        self.cover_image_label.grid(row=3, column=1, sticky="w")

        self.cover_image_button = ttk.Button(main_frame, text="Durchsuchen...", command=self.select_cover_image)
        self.cover_image_button.grid(row=3, column=2, padx=5)

        # --- File Paths ---
        self.content_file_path = ""
        self.cover_image_path = ""

        # --- Generate Button ---
        self.generate_button = ttk.Button(main_frame, text="E-Book generieren", command=self.generate_ebook)
        self.generate_button.grid(row=4, column=0, columnspan=3, pady=20)

    def select_content_file(self):
        """Opens a file dialog to select the content file."""
        from tkinter import filedialog
        filetypes = (
            ('Text files', '*.txt'),
            ('Word documents', '*.docx'),
            ('PDF files', '*.pdf'),
            ('All files', '*.*')
        )
        filepath = filedialog.askopenfilename(title="Inhaltsdatei auswählen", filetypes=filetypes)
        if filepath:
            self.content_file_path = filepath
            self.content_file_label.config(text=filepath.split('/')[-1], foreground="black")

    def select_cover_image(self):
        """Opens a file dialog to select the cover image."""
        from tkinter import filedialog
        filetypes = (
            ('Image files', '*.jpg *.jpeg *.png'),
            ('All files', '*.*')
        )
        filepath = filedialog.askopenfilename(title="Coverbild auswählen", filetypes=filetypes)
        if filepath:
            self.cover_image_path = filepath
            self.cover_image_label.config(text=filepath.split('/')[-1], foreground="black")

    def generate_ebook(self):
        """Gathers data from the GUI and calls the ebook generator function."""
        from tkinter import filedialog
        from tkinter import messagebox
        from ebook_generator import process_and_create_ebook

        # Get data from GUI
        title = self.title_entry.get()
        author = self.author_entry.get()

        # Basic validation
        if not all([title, author, self.content_file_path, self.cover_image_path]):
            messagebox.showerror("Fehler", "Bitte füllen Sie alle Felder aus und wählen Sie beide Dateien aus.")
            return

        # Ask for output file path
        output_path = filedialog.asksaveasfilename(
            defaultextension=".epub",
            filetypes=[("EPUB files", "*.epub")],
            title="E-Book speichern unter..."
        )
        if not output_path:
            return # User cancelled

        try:
            # Note: The 'css_file' is hardcoded for now. This could be a GUI option later.
            process_and_create_ebook(
                content_file=self.content_file_path,
                cover_image=self.cover_image_path,
                output_file=output_path,
                title=title,
                author=author,
                css_file='ebook_generator/style.css'
            )
            messagebox.showinfo("Erfolg", f"E-Book erfolgreich unter {output_path} gespeichert!")
        except Exception as e:
            messagebox.showerror("Fehler", f"Ein Fehler ist aufgetreten:\n{e}")


if __name__ == "__main__":
    app = EbookGeneratorApp()
    app.mainloop()
