import os
from cryptography.fernet import Fernet

class SecureTransfer:
    def __init__(self):
        self.key_file = "secret.key"
        self.key = self._load_or_generate_key()
        self.cipher = Fernet(self.key)
        self.upload_dir = "uploads"
        if not os.path.exists(self.upload_dir):
            os.makedirs(self.upload_dir)

    def _load_or_generate_key(self):
        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(key)
            return key

    def encrypt_and_save(self, filename, data):
        encrypted_data = self.cipher.encrypt(data)
        filepath = os.path.join(self.upload_dir, filename + ".enc")
        with open(filepath, "wb") as f:
            f.write(encrypted_data)
        return filepath

    def decrypt_file(self, filepath):
        with open(filepath, "rb") as f:
            encrypted_data = f.read()
        decrypted_data = self.cipher.decrypt(encrypted_data)
        return decrypted_data
