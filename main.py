import os
line = "Day three: I've built three status reports for the five-minute task I was actually asked to do, and I still haven't done it."
print(line)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
