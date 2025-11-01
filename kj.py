
def sort_numbers(numbers: List[int]) -> List[int]:
    n = len(numbers)
    for i in range(n):
        for j in range(0, n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

sonlar = [5, 2, 9, 1, 7]
natija = sort_numbers(sonlar)
print(natija)