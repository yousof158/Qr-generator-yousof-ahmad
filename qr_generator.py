import tkinter as tk
from tkinter import ttk, messagebox
import qrcode
from PIL import Image, ImageTk
from tkinter.filedialog import asksaveasfilename

qr_image=None

def generate_qrcode():
    global qr_image
    url = link_entry.get()
    if not url:
        messagebox.showerror("Error", "Please enter a valid URL.")
        return
    # Generate the QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # Create and save the QR code image
    qr_image = qr.make_image(fill_color="#3bffaa", back_color="white")
    
    qr_image.save("qrcode.png")

    # Display the QR code
    qr_image_tk = ImageTk.PhotoImage(Image.open("qrcode.png"))
    qr_label.config(image=qr_image_tk)
    qr_label.image = qr_image_tk
    messagebox.showinfo("Success", "QR Code generated successfully!")




def save_as():
    path = asksaveasfilename(defaultextension="png",
         filetypes=[("Png Files", "*.png"), ("All Files", "*.*")])
    if not path:
        return
    qr_image.save(path)
    messagebox.showinfo("Saved", f"QR Code saved to:\n{path}")




window=tk.Tk()
window.title("Yousof's Qr_code Generator App")
window.geometry("600x400")
# window.configure(bg="#f0f474")                
topbar = tk.Frame(window)
topbar.pack(side="top", pady=5)
below_top=tk.Frame(window,pady=10)
below_top.pack(side="top",pady=5)

# enter link
enter_link = tk.Label(topbar, text="Enter the link:")
enter_link.pack(padx=5,pady=5)

# enter link box
link_entry=tk.Entry(topbar,width=100)
link_entry.pack(side="left",padx=5)

# enter button
btn_enter=tk.Button(below_top, text="Generate QR Code" , command=generate_qrcode)
btn_enter.pack(side="top",pady=5)
btn_enter.configure(bg="#f0f4f7")

# qr button
qr_label = tk.Label(window, background="#f0f4f7")
qr_label.pack(pady=10)



# # save button
save_btn=tk.Button(below_top,text="Save as",command=save_as,padx=5)
save_btn.pack(pady=10)















window.mainloop()