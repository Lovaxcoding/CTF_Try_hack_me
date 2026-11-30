with open("_journal.zip", "rb") as f:
    data = f.read()

print("Avant :", data[:4].hex())          # ffd8ffd8
data = b"PK\x03\x04" + data[4:]           # patch
print("Après :", data[:4].hex())          # 504b0304

with open("journal_fixed.zip", "wb") as f:
    f.write(data)
