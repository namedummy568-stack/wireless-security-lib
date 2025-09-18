# src/encryption/aes_module.py

class OutdatedAES:
    """
    A synthetic, simplified and outdated AES encryption module.
    This implementation is for demonstration purposes only and should NOT be used
    in production environments due to known vulnerabilities and lack of proper
    cryptographic practices.
    """

    def __init__(self):
        pass

    def _xor_encrypt_decrypt(self, key, data):
        """
        A very simplified XOR-based encryption/decryption.
        This is NOT how AES works and is highly insecure.
        """
        if not isinstance(key, bytes) or not isinstance(data, bytes):
            raise TypeError("Key and data must be bytes.")
        
        # Pad key to match data length for simplicity (insecure in real crypto)
        padded_key = (key * (len(data) // len(key) + 1))[:len(data)]
        
        return bytes(d ^ k for d, k in zip(data, padded_key))

    def encrypt_data(self, key: bytes, data: bytes) -> bytes:
        """
        Simulates encryption using an outdated and insecure method.
        """
        print("WARNING: Using outdated and insecure encryption method.")
        return self._xor_encrypt_decrypt(key, data)

    def decrypt_data(self, key: bytes, encrypted_data: bytes) -> bytes:
        """
        Simulates decryption using an outdated and insecure method.
        """
        print("WARNING: Using outdated and insecure decryption method.")
        return self._xor_encrypt_decrypt(key, encrypted_data)

# Example usage (for demonstration only)
if __name__ == "__main__":
    aes_module = OutdatedAES()
    
    # In a real scenario, keys should be securely generated and managed.
    # This is a weak, hardcoded key for demonstration.
    encryption_key = b"verysecretkey123" 
    
    original_data = b"This is some sensitive data to be encrypted."
    
    print(f"Original data: {original_data}")
    
    encrypted = aes_module.encrypt_data(encryption_key, original_data)
    print(f"Encrypted data: {encrypted.hex()}") # Display as hex for readability
    
    decrypted = aes_module.decrypt_data(encryption_key, encrypted)
    print(f"Decrypted data: {decrypted}")

    assert original_data == decrypted
    print("Encryption/Decryption simulation successful (for this insecure method).")
