def build_table(pattern, alphabet):
    table = []
    for state in range(len(pattern) + 1):
        row = {}
        for char in alphabet:
            text = pattern[:state] + char
            next_state = min(len(pattern), len(text))
            while next_state > 0 and not text.endswith(pattern[:next_state]):
                next_state -= 1
            row[char] = next_state
        table.append(row)
    return table

def search(text, pattern):
    if pattern == "":
        return 0
    table = build_table(pattern, set(text + pattern))
    state = 0
    for i, char in enumerate(text):
        state = table[state].get(char, 0)
        if state == len(pattern):
            return i - len(pattern) + 1
    return -1

text = "AABAACAADAABAABA"
pattern = "AABA"
print("Pattern position:", search(text, pattern))
