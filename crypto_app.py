import tkinter as tk
from tkinter import messagebox, scrolledtext
import hashlib
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from Crypto.Cipher import AES, DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import bcrypt


class CryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Actividad de Criptografía")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Variables para almacenar claves generadas
        self.fernet_key = None
        self.rsa_private_key = None
        self.rsa_public_key = None
        self.aes_key = None
        self.des_key = None

        self.setup_ui()

    def setup_ui(self):
        # Título
        title_frame = tk.Frame(self.root, bg="#2c3e50", pady=15)
        title_frame.pack(fill=tk.X)

        title_label = tk.Label(
            title_frame,
            text="Actividad de Criptografía",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack()

        subtitle_label = tk.Label(
            title_frame,
            text="Equipo 2",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitle_label.pack()

        # Frame principal
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Método de encriptación
        method_frame = tk.LabelFrame(main_frame, text="Método de Criptografía", font=("Arial", 11, "bold"), padx=10, pady=10)
        method_frame.pack(fill=tk.X, pady=(0, 15))

        self.method_var = tk.StringVar(value="caesar")

        methods = [
            ("Cifrado César", "caesar"),
            ("Base64 (Codificación)", "base64"),
            ("MD5 Hash", "md5"),
            ("SHA-256 Hash", "sha256"),
            ("bcrypt Hash", "bcrypt"),
            ("Fernet (Simétrico)", "fernet"),
            ("AES (Simétrico)", "aes"),
            ("DES (Simétrico)", "des"),
            ("RSA (Asimétrico)", "rsa")
        ]

        row = 0
        col = 0
        for text, value in methods:
            rb = tk.Radiobutton(
                method_frame,
                text=text,
                variable=self.method_var,
                value=value,
                font=("Arial", 10),
                command=self.on_method_change
            )
            rb.grid(row=row, column=col, sticky=tk.W, padx=10, pady=5)
            col += 1
            if col > 2:
                col = 0
                row += 1

        # Frame de entrada
        input_frame = tk.LabelFrame(main_frame, text="Entrada", font=("Arial", 11, "bold"), padx=10, pady=10)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

        tk.Label(input_frame, text="Texto:", font=("Arial", 10)).pack(anchor=tk.W)
        self.input_text = scrolledtext.ScrolledText(input_frame, height=6, font=("Courier", 10), wrap=tk.WORD)
        self.input_text.pack(fill=tk.BOTH, expand=True, pady=(5, 10))

        # Frame de parámetros adicionales
        self.params_frame = tk.Frame(input_frame)
        self.params_frame.pack(fill=tk.X, pady=(0, 10))

        self.param_label = tk.Label(self.params_frame, text="Desplazamiento César:", font=("Arial", 10))
        self.param_label.pack(side=tk.LEFT)

        self.caesar_shift = tk.Spinbox(self.params_frame, from_=1, to=25, width=10, font=("Arial", 10))
        self.caesar_shift.delete(0, tk.END)
        self.caesar_shift.insert(0, "3")
        self.caesar_shift.pack(side=tk.LEFT, padx=(5, 0))

        # Botones de acción
        button_frame = tk.Frame(input_frame)
        button_frame.pack(fill=tk.X)

        self.encrypt_btn = tk.Button(
            button_frame,
            text="Encriptar",
            command=self.encrypt,
            bg="#27ae60",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        self.encrypt_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.decrypt_btn = tk.Button(
            button_frame,
            text="Desencriptar",
            command=self.decrypt,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        self.decrypt_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.clear_btn = tk.Button(
            button_frame,
            text="Limpiar",
            command=self.clear_all,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8,
            cursor="hand2"
        )
        self.clear_btn.pack(side=tk.LEFT)

        # Frame de salida
        output_frame = tk.LabelFrame(main_frame, text="Resultado", font=("Arial", 11, "bold"), padx=10, pady=10)
        output_frame.pack(fill=tk.BOTH, expand=True)

        self.output_text = scrolledtext.ScrolledText(output_frame, height=8, font=("Courier", 10), wrap=tk.WORD, bg="#ecf0f1")
        self.output_text.pack(fill=tk.BOTH, expand=True)

        # Información del método
        self.info_label = tk.Label(
            main_frame,
            text="Información: Cifrado César: Desplaza cada letra del alfabeto un número fijo de posiciones.",
            font=("Arial", 9, "italic"),
            fg="#7f8c8d",
            wraplength=850,
            justify=tk.LEFT
        )
        self.info_label.pack(fill=tk.X, pady=(10, 0))

        self.on_method_change()

    def on_method_change(self):
        method = self.method_var.get()

        # Actualizar visibilidad de parámetros
        for widget in self.params_frame.winfo_children():
            widget.pack_forget()

        if method == "caesar":
            self.param_label.config(text="Desplazamiento César:")
            self.param_label.pack(side=tk.LEFT)
            self.caesar_shift.pack(side=tk.LEFT, padx=(5, 0))
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "Información: Cifrado César: Desplaza cada letra del alfabeto un número fijo de posiciones. Es un cifrado de sustitución simple."

        elif method == "base64":
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "Información: Base64: Codificación (no encriptación) que convierte datos binarios en texto ASCII. Reversible pero sin seguridad."

        elif method == "md5":
            self.decrypt_btn.config(state=tk.DISABLED)
            info = "Información: MD5: Función hash criptográfica que produce un valor de 128 bits. Unidireccional - no se puede desencriptar."

        elif method == "sha256":
            self.decrypt_btn.config(state=tk.DISABLED)
            info = "Información: SHA-256: Función hash segura que produce un valor de 256 bits. Más seguro que MD5. Unidireccional."

        elif method == "bcrypt":
            self.decrypt_btn.config(state=tk.DISABLED)
            info = "Información: bcrypt: Función hash diseñada para contraseñas con 'salt' automático. Muy seguro y resistente a fuerza bruta."

        elif method == "fernet":
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "Información: Fernet: Cifrado simétrico moderno basado en AES-128. Usa la misma clave para encriptar y desencriptar."

        elif method == "aes":
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "Información: AES: Advanced Encryption Standard. Cifrado simétrico muy seguro usado mundialmente (banca, gobierno, etc.)."

        elif method == "des":
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "DES: Data Encryption Standard. Cifrado simétrico antiguo, ahora considerado inseguro. Solo para fines educativos."

        elif method == "rsa":
            self.decrypt_btn.config(state=tk.NORMAL)
            info = "RSA: Cifrado asimétrico que usa dos claves (pública y privada). La pública encripta, la privada desencripta."

        self.info_label.config(text=info)

    def caesar_cipher(self, text, shift, decrypt=False):
        if decrypt:
            shift = -shift

        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            else:
                result += char
        return result

    def encrypt(self):
        try:
            text = self.input_text.get("1.0", tk.END).strip()
            if not text:
                messagebox.showwarning("Advertencia", "Por favor ingresa un texto para encriptar.")
                return

            method = self.method_var.get()
            result = ""

            if method == "caesar":
                shift = int(self.caesar_shift.get())
                result = self.caesar_cipher(text, shift)

            elif method == "base64":
                result = base64.b64encode(text.encode()).decode()

            elif method == "md5":
                result = hashlib.md5(text.encode()).hexdigest()

            elif method == "sha256":
                result = hashlib.sha256(text.encode()).hexdigest()

            elif method == "bcrypt":
                result = bcrypt.hashpw(text.encode(), bcrypt.gensalt()).decode()

            elif method == "fernet":
                if not self.fernet_key:
                    self.fernet_key = Fernet.generate_key()
                f = Fernet(self.fernet_key)
                encrypted = f.encrypt(text.encode())
                result = f"Clave: {self.fernet_key.decode()}\n\nTexto encriptado:\n{encrypted.decode()}"

            elif method == "aes":
                if not self.aes_key:
                    self.aes_key = get_random_bytes(16)
                cipher = AES.new(self.aes_key, AES.MODE_CBC)
                ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
                iv = base64.b64encode(cipher.iv).decode()
                ct = base64.b64encode(ct_bytes).decode()
                key_str = base64.b64encode(self.aes_key).decode()
                result = f"Clave: {key_str}\nIV: {iv}\n\nTexto encriptado:\n{ct}"

            elif method == "des":
                if not self.des_key:
                    self.des_key = get_random_bytes(8)
                cipher = DES.new(self.des_key, DES.MODE_CBC)
                ct_bytes = cipher.encrypt(pad(text.encode(), DES.block_size))
                iv = base64.b64encode(cipher.iv).decode()
                ct = base64.b64encode(ct_bytes).decode()
                key_str = base64.b64encode(self.des_key).decode()
                result = f"Clave: {key_str}\nIV: {iv}\n\nTexto encriptado:\n{ct}"

            elif method == "rsa":
                if not self.rsa_private_key:
                    self.rsa_private_key = rsa.generate_private_key(
                        public_exponent=65537,
                        key_size=2048,
                        backend=default_backend()
                    )
                    self.rsa_public_key = self.rsa_private_key.public_key()

                encrypted = self.rsa_public_key.encrypt(
                    text.encode(),
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                result = base64.b64encode(encrypted).decode()

            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)

        except Exception as e:
            messagebox.showerror("Error", f"Error al encriptar: {str(e)}")

    def decrypt(self):
        try:
            text = self.input_text.get("1.0", tk.END).strip()
            if not text:
                messagebox.showwarning("Advertencia", "Por favor ingresa un texto para desencriptar.")
                return

            method = self.method_var.get()
            result = ""

            if method == "caesar":
                shift = int(self.caesar_shift.get())
                result = self.caesar_cipher(text, shift, decrypt=True)

            elif method == "base64":
                result = base64.b64decode(text.encode()).decode()

            elif method == "fernet":
                if not self.fernet_key:
                    messagebox.showerror("Error", "No hay clave Fernet disponible. Primero encripta algo.")
                    return
                f = Fernet(self.fernet_key)
                result = f.decrypt(text.encode()).decode()

            elif method == "aes":
                if not self.aes_key:
                    messagebox.showerror("Error", "No hay clave AES disponible. Primero encripta algo.")
                    return
                lines = text.split('\n')
                iv = base64.b64decode(lines[1].split(': ')[1])
                ct = base64.b64decode(lines[4])
                cipher = AES.new(self.aes_key, AES.MODE_CBC, iv)
                result = unpad(cipher.decrypt(ct), AES.block_size).decode()

            elif method == "des":
                if not self.des_key:
                    messagebox.showerror("Error", "No hay clave DES disponible. Primero encripta algo.")
                    return
                lines = text.split('\n')
                iv = base64.b64decode(lines[1].split(': ')[1])
                ct = base64.b64decode(lines[4])
                cipher = DES.new(self.des_key, DES.MODE_CBC, iv)
                result = unpad(cipher.decrypt(ct), DES.block_size).decode()

            elif method == "rsa":
                if not self.rsa_private_key:
                    messagebox.showerror("Error", "No hay clave RSA disponible. Primero encripta algo.")
                    return
                encrypted_bytes = base64.b64decode(text.encode())
                decrypted = self.rsa_private_key.decrypt(
                    encrypted_bytes,
                    padding.OAEP(
                        mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(),
                        label=None
                    )
                )
                result = decrypted.decode()

            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)

        except Exception as e:
            messagebox.showerror("Error", f"Error al desencriptar: {str(e)}")

    def clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)


def main():
    root = tk.Tk()
    app = CryptoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()