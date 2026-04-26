import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# ================= Encryption =================
def encrypt(message, key):
    return ''.join(chr(ord(m) ^ ord(key[i % len(key)])) for i, m in enumerate(message))

def decrypt(cipher, key):
    return encrypt(cipher, key)

# ================= Steganography =================
def encode_image(image_path, message):
    img = Image.open(image_path)
    binary_msg = ''.join(format(ord(c), '08b') for c in message) + '1111111111111110'
    data = list(img.getdata())

    new_data = []
    msg_index = 0

    for pixel in data:
        r, g, b = pixel

        if msg_index < len(binary_msg):
            r = (r & ~1) | int(binary_msg[msg_index])
            msg_index += 1
        if msg_index < len(binary_msg):
            g = (g & ~1) | int(binary_msg[msg_index])
            msg_index += 1
        if msg_index < len(binary_msg):
            b = (b & ~1) | int(binary_msg[msg_index])
            msg_index += 1

        new_data.append((r, g, b))

    img.putdata(new_data)
    return img

def decode_image(image_path):
    img = Image.open(image_path)
    data = list(img.getdata())

    binary = ""
    for pixel in data:
        for val in pixel[:3]:
            binary += str(val & 1)

    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    message = ""

    for c in chars:
        if c == '11111110':
            break
        message += chr(int(c, 2))

    return message

# ================= APP =================
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("StegoChat Pro")
        self.root.geometry("900x600")
        self.root.configure(bg="#0f172a")  # DARK BLUE

        self.font_title = ("Segoe UI", 22, "bold")
        self.font_label = ("Segoe UI", 12)
        self.font_entry = ("Segoe UI", 11)

        self.show_login()

    # ================= LOGIN =================
    def show_login(self):
        self.clear()

        tk.Label(self.root, text="🔐 StegoChat Login",
                 font=self.font_title, bg="#0f172a", fg="white").pack(pady=30)

        tk.Label(self.root, text="Username",
                 font=self.font_label, bg="#0f172a", fg="white").pack()
        self.username = tk.Entry(self.root, font=self.font_entry, width=30)
        self.username.pack(pady=5)

        tk.Label(self.root, text="Password",
                 font=self.font_label, bg="#0f172a", fg="white").pack()
        self.password = tk.Entry(self.root, show="*", font=self.font_entry, width=30)
        self.password.pack(pady=5)

        tk.Button(self.root, text="Login", width=20,
                  bg="#22c55e", fg="white",
                  command=self.login).pack(pady=20)

    def login(self):
        if self.username.get() and self.password.get():
            self.dashboard()
        else:
            messagebox.showerror("Error", "Enter Username & Password")

    # ================= DASHBOARD =================
    def dashboard(self):
        self.clear()

        tk.Label(self.root, text="📊 Dashboard",
                 font=self.font_title, bg="#0f172a", fg="white").pack(pady=30)

        tk.Button(self.root, text="Hide Message", width=25,
                  bg="#3b82f6", fg="white",
                  command=self.hide_page).pack(pady=10)

        tk.Button(self.root, text="Extract Message", width=25,
                  bg="#f97316", fg="white",
                  command=self.extract_page).pack(pady=10)

    # ================= HIDE PAGE =================
    def hide_page(self):
        self.clear()

        tk.Label(self.root, text="🖼️ Hide Message",
                 font=self.font_title, bg="#0f172a", fg="white").pack(pady=20)

        tk.Label(self.root, text="Enter Message",
                 font=self.font_label, bg="#0f172a", fg="white").pack()
        self.msg = tk.Entry(self.root, width=40)
        self.msg.pack(pady=5)

        tk.Label(self.root, text="Enter Key",
                 font=self.font_label, bg="#0f172a", fg="white").pack()
        self.key = tk.Entry(self.root, width=40)
        self.key.pack(pady=5)

        tk.Button(self.root, text="Select Image",
                  command=self.select_image).pack(pady=10)

        self.img_label = tk.Label(self.root, bg="#0f172a")
        self.img_label.pack()

        tk.Button(self.root, text="Hide Message",
                  bg="#22c55e", fg="white",
                  command=self.hide).pack(pady=10)

        tk.Button(self.root, text="Save Image",
                  bg="#eab308", fg="black",
                  command=self.save_image).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.dashboard).pack(pady=10)

    def select_image(self):
        self.image_path = filedialog.askopenfilename()
        img = Image.open(self.image_path).resize((200, 200))
        self.tk_img = ImageTk.PhotoImage(img)
        self.img_label.config(image=self.tk_img)

    def hide(self):
        encrypted = encrypt(self.msg.get(), self.key.get())
        self.output_img = encode_image(self.image_path, encrypted)

        messagebox.showinfo("Success", "Message Hidden! Now click SAVE.")

    def save_image(self):
        file = filedialog.asksaveasfilename(defaultextension=".png")
        if file:
            self.output_img.save(file)
            messagebox.showinfo("Saved", "Image Saved Successfully!")

    # ================= EXTRACT =================
    def extract_page(self):
        self.clear()

        tk.Label(self.root, text="🔍 Extract Message",
                 font=self.font_title, bg="#0f172a", fg="white").pack(pady=20)

        tk.Label(self.root, text="Enter Key",
                 font=self.font_label, bg="#0f172a", fg="white").pack()
        self.key2 = tk.Entry(self.root, width=40)
        self.key2.pack(pady=5)

        tk.Button(self.root, text="Select Image",
                  command=self.select_extract).pack(pady=10)

        self.img_label2 = tk.Label(self.root, bg="#0f172a")
        self.img_label2.pack()

        tk.Button(self.root, text="Extract Message",
                  bg="#f97316", fg="white",
                  command=self.extract).pack(pady=10)

        self.result = tk.Label(self.root, text="",
                               bg="#0f172a", fg="white", font=self.font_label)
        self.result.pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.dashboard).pack()

    def select_extract(self):
        self.extract_path = filedialog.askopenfilename()
        img = Image.open(self.extract_path).resize((200, 200))
        self.tk_img2 = ImageTk.PhotoImage(img)
        self.img_label2.config(image=self.tk_img2)

    def extract(self):
        hidden = decode_image(self.extract_path)
        decrypted = decrypt(hidden, self.key2.get())
        self.result.config(text="Message: " + decrypted)

    # ================= UTILITY =================
    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

# ================= RUN =================
root = tk.Tk()
app = App(root)
root.mainloop()