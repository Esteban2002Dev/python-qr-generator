import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from PIL import Image, ImageTk, ImageDraw
import qrcode
from colorthief import ColorThief

def adjust_color(color, factor=0.5):
    return tuple(int(c * factor) for c in color)

def generate_qr():
    url = url_entry.get()
    if not url:
        messagebox.showwarning("Advertencia", "Por favor, ingresa una URL.")
        return
    
    image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
    if not image_path:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una imagen.")
        return
    
    color_thief = ColorThief(image_path)
    dominant_color = color_thief.get_color(quality=1)
    adjusted_color = adjust_color(dominant_color)
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill_color=adjusted_color, back_color='Transparent').convert('RGBA')
    
    logo = Image.open(image_path)
    
    qr_size = qr_img.size[0]
    logo_size = qr_size // 4
    logo.thumbnail((logo_size, logo_size), Image.LANCZOS)
    
    pos = ((qr_img.size[0] - logo.size[0]) // 2, (qr_img.size[1] - logo.size[1]) // 2)
    qr_img.paste(logo, pos, logo.convert("RGBA"))
    
    qr_img.show()
    save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if save_path:
        qr_img.save(save_path)
        messagebox.showinfo("Éxito", f"QR guardado en {save_path}")

root = tk.Tk()
root.title("Generador de QR con Imagen")

tk.Label(root, text="Ingresa la URL:").pack(pady=10)
url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=10)

generate_button = tk.Button(root, text="Generar QR", command=generate_qr)
generate_button.pack(pady=20)

root.mainloop()
