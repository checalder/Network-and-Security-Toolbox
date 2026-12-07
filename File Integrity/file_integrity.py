import hashlib


# Keep sample file contents in memory for the lab.
files = {
    "settings.txt": b"debug=false\n",
    "notes.txt": b"Workshop notes\n",
    "readme.txt": b"Lab files\n",
}

# Save the original SHA-256 hash of each file.
baseline = {name: hashlib.sha256(contents).hexdigest() for name, contents in files.items()}

# Simulate changing, removing, and adding a file.
files["settings.txt"] = b"debug=true\n"
del files["notes.txt"]
files["extra.txt"] = b"New file\n"

current = {name: hashlib.sha256(contents).hexdigest() for name, contents in files.items()}
for name in sorted(baseline.keys() | current.keys()):
    if name not in baseline:
        print("Added:", name)
    elif name not in current:
        print("Deleted:", name)
    elif baseline[name] != current[name]:
        print("Modified:", name)
    else:
        print("Unchanged:", name)
