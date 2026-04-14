# CIA Crypto Demo

## What the script does
1. Get input (message or file)
2. Hash data with SHA-256
3. Make random key
4. Encrypt data (AES/Fernet)
5. Decrypt data
6. Compare hashes for integrity

## CIA Breakdown

### Confidentiality
- Data is encrypted with AES (Fernet).
- Only someone with the key can read it.

### Integrity
- Script hashes data before and after.
- If hashes match, data was not changed.

### Availability
- Runs locally in Python.
- Works with text or files.
- No internet needed.

## Entropy + Key Generation
- Key is made with `Fernet.generate_key()`.
- Uses high‑entropy random bytes.
- High entropy = harder to guess.
- New key each run unless saved.

## How to run
1. Install:
   pip install cryptography

2. Run:
   python secure_app.py

3. Pick input type  1,2    (if 2 Test123.txt)
4. Watch it hash → encrypt → decrypt → verify
“Hey, this is my CIA demo project.
I’m running the Python script in VS Code.

First, I’ll show option 1.
I run the script, choose 1, type a message, and the program hashes it, encrypts it, decrypts it, and shows that the hashes match. That proves confidentiality, integrity, and availability.

Now I’ll show option 2.
I run the script again, choose 2, and enter my file name.
The script reads the file, hashes it, encrypts it, decrypts it, and compares the hashes.
Since the hashes match, integrity is verified, and the decrypted text matches the file.
