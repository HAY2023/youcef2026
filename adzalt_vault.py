import customtkinter as ctk
from tkinter import filedialog
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import json
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

CONFIG_FILE = "config.json"

def get_save_path():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f).get("path")
    return None

def save_config(path):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump({"path": path}, f)

def generate_key(master_password):
    salt = b'adzalt_secure_salt_2026'
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(), length=32, salt=salt, iterations=390000,
    )
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode()))

def encrypt_data(secret_text, master_password):
    key = generate_key(master_password)
    f = Fernet(key)
    return f.encrypt(secret_text.encode()).decode()

class AdzaltVaultApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Adzalt Cyber-Vault 4.0.0")
        self.geometry("650x550")
        self.resizable(False, False)
        
        self.db_path = get_save_path()
        if not self.db_path:
            self.setup_first_run()
        else:
            self.setup_main_ui()

    def setup_first_run(self):
        self.label = ctk.CTkLabel(self, text="مرحباً بك في ADZALT VAULT\nيرجى اختيار مجلد لحفظ قاعدة بياناتك المشفرة", font=ctk.CTkFont(size=20, weight="bold"), text_color="#00f2ff")
        self.label.pack(pady=(150, 30))
        
        self.select_btn = ctk.CTkButton(self, text="اختيار مجلد الحفظ 📁", command=self.choose_folder, width=300, height=50, font=ctk.CTkFont(size=16, weight="bold"))
        self.select_btn.pack(pady=20)

    def choose_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.db_path = os.path.join(folder, "adzalt_database.json")
            save_config(self.db_path)
            for widget in self.winfo_children():
                widget.destroy()
            self.setup_main_ui()

    def setup_main_ui(self):
        self.title_label = ctk.CTkLabel(self, text="ADZALT VAULT", font=ctk.CTkFont(size=32, weight="bold"), text_color="#00f2ff")
        self.title_label.pack(pady=(40, 20))

        self.app_entry = ctk.CTkEntry(self, placeholder_text="اسم التطبيق أو الموقع (مثال: GitHub)", width=450, height=45, border_color="#00f2ff")
        self.app_entry.pack(pady=10)

        self.secret_entry = ctk.CTkEntry(self, placeholder_text="النص السري (كلمة المرور)", show="*", width=450, height=45, border_color="#00f2ff")
        self.secret_entry.pack(pady=10)

        self.master_entry = ctk.CTkEntry(self, placeholder_text="مفتاح التشفير (Master Key)", show="*", width=450, height=45, border_color="#ff0055")
        self.master_entry.pack(pady=10)

        self.save_button = ctk.CTkButton(self, text="تشفير وحفظ محلياً 🔒", command=self.save_data, width=450, height=50, fg_color="#00f2ff", text_color="black", hover_color="#00b3cc", font=ctk.CTkFont(weight="bold", size=15))
        self.save_button.pack(pady=20)
        
        self.status_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=14))
        self.status_label.pack(pady=5)

        self.path_label = ctk.CTkLabel(self, text=f"مسار الحفظ: {self.db_path}", font=("Arial", 11), text_color="gray")
        self.path_label.pack(side="bottom", pady=10)

    def save_data(self):
        app_name = self.app_entry.get()
        secret = self.secret_entry.get()
        master = self.master_entry.get()

        if not app_name or not secret or not master:
            self.status_label.configure(text="⚠️ يرجى ملء جميع الحقول!", text_color="#ff0055")
            return

        try:
            encrypted_secret = encrypt_data(secret, master)
            data = {"app": app_name, "encrypted_secret": encrypted_secret}
            with open(self.db_path, "a", encoding="utf-8") as file:
                file.write(json.dumps(data) + "\n")
            
            self.status_label.configure(text="✅ تم التشفير والحفظ بنجاح!", text_color="#00f2ff")
            self.app_entry.delete(0, 'end')
            self.secret_entry.delete(0, 'end')
        except Exception as e:
            self.status_label.configure(text=f"❌ خطأ داخلي: {str(e)}", text_color="#ff0055")

if __name__ == "__main__":
    app = AdzaltVaultApp()
    app.mainloop()