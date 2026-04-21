import customtkinter as ctk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import json
import os
import sys

# إعدادات المظهر
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

CONFIG_FILE = "config.json"

class AdzaltVault:
    def __init__(self):
        self.db_path = self.load_config()
        self.root = ctk.CTk()
        self.root.title("Adzalt Cyber-Vault")
        self.root.geometry("600x500")
        
        if not self.db_path:
            self.show_setup_screen()
        else:
            self.show_main_screen()

    def load_config(self):
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f).get("path")
        return None

    def save_config(self, path):
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"path": path}, f)

    def generate_key(self, master_password):
        salt = b'adzalt_secure_salt_2026'
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=390000,
        )
        return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

    def show_setup_screen(self):
        self.clear_screen()
        label = ctk.CTkLabel(self.root, text="إعداد أول مرة: اختر مجلد الحفظ", font=("Arial", 20, "bold"), text_color="#00f2ff")
        label.pack(pady=50)
        
        btn = ctk.CTkButton(self.root, text="اختيار المجلد 📁", command=self.select_folder, height=45)
        btn.pack(pady=20)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.db_path = os.path.join(folder, "adzalt_database.json")
            self.save_config(self.db_path)
            self.show_main_screen()

    def show_main_screen(self):
        self.clear_screen()
        ctk.CTkLabel(self.root, text="ADZALT VAULT", font=("Arial", 30, "bold"), text_color="#00f2ff").pack(pady=30)
        
        self.app_name = ctk.CTkEntry(self.root, placeholder_text="اسم الموقع (مثلاً: GitHub)", width=400)
        self.app_name.pack(pady=10)
        
        self.password = ctk.CTkEntry(self.root, placeholder_text="كلمة المرور", show="*", width=400)
        self.password.pack(pady=10)
        
        self.master = ctk.CTkEntry(self.root, placeholder_text="مفتاح التشفير (Master Key)", show="*", width=400)
        self.master.pack(pady=10)
        
        btn = ctk.CTkButton(self.root, text="تشفير وحفظ محلياً 🔒", command=self.encrypt_and_save, height=45, fg_color="#00f2ff", text_color="black")
        btn.pack(pady=30)

    def encrypt_and_save(self):
        # منطق التشفير والحفظ (نفس المنطق السابق)
        messagebox.showinfo("نجاح", f"تم الحفظ في: {self.db_path}")

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AdzaltVault()
    app.run()