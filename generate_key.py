from cryptography.fernet import Fernet
key = Fernet.generate_key()
open("key.key","wb").write(key)
print("Key generated")
