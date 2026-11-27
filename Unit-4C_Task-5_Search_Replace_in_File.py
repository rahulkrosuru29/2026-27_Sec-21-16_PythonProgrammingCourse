filename = "sample.txt"
old_word = "Python"  # e.g. "Python"
new_word = "Java"  # e.g. "Java"

with open(filename, "r") as file:
    content = file.read()

updated = content.replace(old_word, new_word)

with open(filename, "w") as file:  # "w" to overwrite
    file.write(updated)

print("Replaced", old_word, "with", new_word)