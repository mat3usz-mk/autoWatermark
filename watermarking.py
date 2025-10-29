from tkinter import *
from PIL import Image, ImageTk
from tkinter import filedialog, ttk, messagebox
import os

Gui = Tk()
Gui.title("Watermark App")
Gui.geometry("500x600")
Gui.resizable(width=True, height=True)


img_ref = None
main_img = None
watermark_img = None
combined_img = None


def openfile(title="Wybierz plik obrazu"):
    filename = filedialog.askopenfilename(
        title=title,
        filetypes=[("Pliki graficzne", "*.jpg;*.jpeg;*.png;*.bmp;*.gif")]
    )
    return filename

def open_main_img():
    global main_img
    filename = openfile("Wybierz główny obraz")
    if not filename:
        return
    main_img = Image.open(filename).convert("RGBA")
    show_preview(main_img)
    messagebox.showinfo("Obraz główny", f"Załadowano: {os.path.basename(filename)}")

def open_watermark_img():
    global watermark_img
    filename = openfile("Wybierz obraz watermarku (np. logo)")
    if not filename:
        return
    watermark_img = Image.open(filename).convert("RGBA")
    messagebox.showinfo("Watermark", f"Załadowano watermark: {os.path.basename(filename)}")

def add_watermark():
    global img_ref, combined_img

    if main_img is None or watermark_img is None:
        messagebox.showwarning("Brak obrazów", "Najpierw wczytaj obraz główny i watermark!")
        return

    
    w_width = int(main_img.width * 0.2)
    aspect_ratio = watermark_img.height / watermark_img.width
    w_height = int(w_width * aspect_ratio)
    resized_wm = watermark_img.resize((w_width, w_height), Image.LANCZOS)

    
    position = (main_img.width - w_width - 10, main_img.height - w_height - 10)

    combined_img = main_img.copy()
    combined_img.alpha_composite(resized_wm, dest=position)

    show_preview(combined_img)
    messagebox.showinfo("Watermark", "Watermark dodany pomyślnie!")

def save_img():
    if combined_img is None:
        messagebox.showwarning("Brak obrazu", "Najpierw dodaj watermark!")
        return

    filepath = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg;*.jpeg"), ("BMP", "*.bmp")],
        title="Zapisz obraz z watermarkiem"
    )

    if not filepath:
        return

    # Konwersja do RGB 
    out = combined_img.convert("RGB")
    out.save(filepath)
    messagebox.showinfo("Zapisano", f"Obraz zapisano jako:\n{os.path.basename(filepath)}")

def show_preview(image):
    global img_ref
    resized = image.convert("RGB").resize((400, 400))
    img_ref = ImageTk.PhotoImage(resized)
    label_img.config(image=img_ref)

#UI
frame_buttons = Frame(Gui)
frame_buttons.pack(pady=15)

btn_main = Button(frame_buttons, text="📂 Otwórz obraz główny", command=open_main_img, width=25)
btn_main.grid(row=0, column=0, padx=5, pady=5)

btn_wm = Button(frame_buttons, text="💧 Otwórz watermark", command=open_watermark_img, width=25)
btn_wm.grid(row=1, column=0, padx=5, pady=5)

btn_add = Button(frame_buttons, text="✨ Dodaj watermark", command=add_watermark, width=25)
btn_add.grid(row=2, column=0, padx=5, pady=5)

btn_save = Button(frame_buttons, text="💾 Zapisz obraz", command=save_img, width=25)
btn_save.grid(row=3, column=0, padx=5, pady=5)


label_img = Label(Gui, text="Podgląd obrazu pojawi się tutaj", bg="#ddd", width=400, height=400)
label_img.pack(pady=15)

Gui.mainloop()
