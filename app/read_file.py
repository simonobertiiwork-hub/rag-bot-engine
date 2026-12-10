with open("data/test.txt", "r", encoding="utf-8") as file:
    text = file.read()

# print(text)

lines = text.split("\n")
# print(lines)

clean_lines = []

for line in lines:
    cleaned = line.strip() 
    if cleaned != "":
        clean_lines.append(cleaned)

clean_text = " ".join(clean_lines)

# print(len(clean_text))

# print(clean_lines)
# print(clean_text)

# print(clean_text[10:20])

start = 0
chunk_size = 50
overlap = 10
chunks = []

if chunk_size > 0 and 0 <= overlap < chunk_size:
    while start < len(clean_text):
        chunk = clean_text[start:start+chunk_size]
        chunks.append(chunk)
        if start + chunk_size >= len(clean_text):
            break
        start += chunk_size - overlap

print(chunks)

# if chunks:
#     print(chunks[-1])

# print(len(chunks))