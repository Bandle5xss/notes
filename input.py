import os

notes = []

current_folder = os.getcwd()

for filename in os.listdir(current_folder):
    if filename.endswith(".txt"):
        title = filename.replace(".txt", "")

        with open(filename, "r", encoding="utf-8") as file:
            description = file.read().strip()

        notes.append((title, description))