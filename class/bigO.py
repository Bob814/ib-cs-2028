def fin_min_max(values: list[int]):
    min = values[0]
    max = values[0]

    for val in values:
        if val < min:
            min = val
    for val in values:
        if val > max:
            max = val

    return min, max

# n = len(values)
# space complexity: O(1)
# time complexity: O(n)
####


def matching_grades(grades: list[float]):
    count = 0

    for i in range(len(grades) - 1):
        for j in range(i + 1, len(grades)):
            if grades[i] == grades[j]:
                count += 1

    return count

# n = len(grades)
# time complexity: n * n = O(n ^ 2)
####


def to_binary(n: int):
    digits = []

    while n > 0:
        digits.append(n % 2)
        n = n // 2

    digits.reverse()
    return digits

# Time complexity: O(logN ^ 2)
# Space complexity: O(logN)

###


def sum_all(n: int):
    sum = 0
    while n > 0:
        sum += n
        n -= 1
    return sum

# Time complexity: O(n)


###
def sum_all_2(n: int):
    sum = n * (n + 1) / 2
    return sum

# time complexity: O(1)


def binary_search(a: list[int], needle: int) -> int:
    """Time complexity: O(logN)

    Args:
        a (list[int]): _description_
        needle (int): _description_

    Returns:
        int: _description_
    """
    n = len(a)
    left = 0    # The left side of the search zone
    right = n - 1

    while left < right - 1:
        mid = (left + right) // 2

        if needle == a[mid]:
            return mid
        elif needle > a[mid]:
            left = mid
        else:
            right = mid

    if a[left] == needle:
        return left

    return -1


binary_search([1, 3, 4, 5, 6, 6, 7], 3)
