filename = "sample.txt"  
text = "Learning file handling in Python."
with open(filename, "w") as file:  # "w"
    file.write(text)
print("Data written to", filename)