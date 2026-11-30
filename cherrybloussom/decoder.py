import base64

with open("journal.txt") as f:
    b64 = f.read()

data = base64.b64decode(b64)

with open("journal.png", "wb") as f:
    f.write(data)

print("taille :", len(data), "octets")
print("signature :", data[:8].hex())
