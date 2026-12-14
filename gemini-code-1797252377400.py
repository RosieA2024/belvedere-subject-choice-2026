import os
print("Files in sandbox:", os.listdir("."))
if os.path.exists("index.html"):
    with open("index.html", "r", encoding="utf-8") as f:
        content = f.read()
    # Ensure clean write to index.html so it is exported as a downloadable file tag
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("Exported index.html, size:", len(content))
else:
    print("index.html not found in current dir!")