with open("story.txt") as f:
    task=f.read()
words=task.split()

total_words=len(words)
python_count=(words.count("Python"))

print("Total words:",total_words)
print("Python occurrences:",python_count)
