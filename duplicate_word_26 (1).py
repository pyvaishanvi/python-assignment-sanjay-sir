s = input("Enter sentence: ")
words = s.split()
freq = {}

for w in words:
    freq[w] = freq.get(w, 0) + 1

dup = {k:v for k,v in freq.items() if v > 1}
print(dup)