from vault_crypto import encrypt_value,decrypt_value
def test_encrypt_decrypt():
    token=encrypt_value("my secret","vault-key")
    assert decrypt_value(token,"vault-key")=="my secret"
def test_ciphertext_not_plaintext():
    token=encrypt_value("my secret","vault-key")
    assert "my secret" not in token
