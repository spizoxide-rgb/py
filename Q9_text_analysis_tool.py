text = input("Enter a paragraph: ")

words = text.lower().split()

frequency = {}

for word in words:
    word = word.strip(".,!?;:")
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

clean_words = [w.strip(".,!?;:") for w in words]
longest = max(clean_words, key=len)

sentences = text.count(".") + text.count("?") + text.count("!")

print("Word frequency:", frequency)
print("Longest word:", longest)
print("Number of words:", len(words))
print("Number of sentences:", sentences)
