def single_number(numbers):
    result = 0
    for number in numbers:
        result ^= number
    return result


numbers = [-1, 0, 0, 7, -1]
print(single_number(numbers))
