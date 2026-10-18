def boyer_moore_search(text, pattern):
    if pattern == "":
        return 0

    last = {}

    for i in range(len(pattern)):
        last[pattern[i]] = i

    shift = 0

    while shift <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            return shift

        bad_char = text[shift + j]
        shift += max(1, j - last.get(bad_char, -1))

    return -1


text = "HERE IS A SIMPLE EXAMPLE"
pattern = "EXAMPLE"
print("Pattern position:", boyer_moore_search(text, pattern))
