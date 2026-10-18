def heapify(numbers, size, root):
    largest = root
    left = 2 * root + 1
    right = 2 * root + 2

    if left < size and numbers[left] > numbers[largest]:
        largest = left

    if right < size and numbers[right] > numbers[largest]:
        largest = right

    if largest != root:
        numbers[root], numbers[largest] = numbers[largest], numbers[root]
        heapify(numbers, size, largest)


def heap_sort(numbers):
    size = len(numbers)

    for i in range(size // 2 - 1, -1, -1):
        heapify(numbers, size, i)

    for i in range(size - 1, 0, -1):
        numbers[0], numbers[i] = numbers[i], numbers[0]
        heapify(numbers, i, 0)


numbers = [4, 10, 3, 5, 1]
heap_sort(numbers)
print("Sorted list:", numbers)
