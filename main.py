# Bus excuse entry: write the bus's one-sentence excuse to /output/entry.txt.
import os

SENTENCE = "Your stop and I have an understanding: I slow down just enough for you to wave, then remember I'm already late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
