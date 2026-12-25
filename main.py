entry = "Sorry, Mum — at 6 a.m. I run 'clear leftovers.' The last pie sat alone, unlabelled, so legally it was a leftover. Now you're labelling Grandad."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
