import re, base64

xml = open("encoded.txt").read()

# Récupérer le contenu de la balise encoded_png filename="cherry-blossom.list"
m = re.search(
    r'<encoded_png[^>]*filename="cherry-blossom\.list"[^>]*>(.*?)</encoded_png>',
    xml, re.DOTALL,
)
assert m, "balise non trouvée"

b64 = m.group(1).strip()
data = base64.b64decode(b64)

with open("cherry-blossom.list", "wb") as f:
    f.write(data)

print("taille :", len(data), "octets")
print("premières lignes :")
print(data[:200].decode(errors="replace"))
