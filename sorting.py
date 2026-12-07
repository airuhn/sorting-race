import random

# holds all the information about the algorithms and data types used in the program

ALGORITHMS = ["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort"]

DATA_TYPES = ["Random", "Nearly sorted", "Reversed", "Few unique"]

# best, average and worst case for each algorithm
COMPLEXITY = {
    "Bubble Sort": ["O(n)", "O(n²)", "O(n²)"],
    "Selection Sort": ["O(n²)", "O(n²)", "O(n²)"],
    "Insertion Sort": ["O(n)", "O(n²)", "O(n²)"],
    "Merge Sort": ["O(n log n)", "O(n log n)", "O(n log n)"],
    "Quick Sort": ["O(n log n)", "O(n log n)", "O(n²)"],
}


# quadratic sorts

def bubble_sort(a, steps):
    # sort list a in ascending order and record every step in steps
    n = len(a)
    swapped = True
    while swapped:
        swapped = False
        for i in range(1, n):
            steps.append(["compare", i - 1, i])
            if a[i - 1] > a[i]:
                a[i - 1], a[i] = a[i], a[i - 1]  # Swap
                steps.append(["swap", i - 1, i])
                swapped = True
        n -= 1  # unsorted list shortened by one element


def selection_sort(a, steps):
    # sort list a in ascending order and record every step in steps
    n = len(a)
    i = 0
    while i < n - 1:
        smallest = i  # index of the smallest value found so far
        j = i + 1
        while j < n:
            steps.append(["compare", smallest, j])
            if a[j] < a[smallest]:
                smallest = j
            j += 1
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]  # Swap
            steps.append(["swap", i, smallest])
        i += 1


def insertion_sort(a, steps):
    # sort list a in ascending order and record every step in steps
    n = len(a)
    i = 1
    while i < n:
        x = a[i]  # x is the value to insert
        j = i - 1
        while j >= 0:
            steps.append(["compare", j, j + 1])
            if x < a[j]:
                a[j + 1] = a[j]  # shift the bigger value to the right
                steps.append(["write", j + 1, a[j]])
                j -= 1
            else:
                break
        a[j + 1] = x  
        if j + 1 != i:
            steps.append(["write", j + 1, x])
        i += 1


# recursive sorts

def merge(left, right, start, steps):
    # merge two sorted lists into one sorted list, recording every step in steps
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        steps.append(["compare", start + i, start + len(left) + j])
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
        steps.append(["write", start + len(result) - 1, result[-1]])
    while i < len(left):  # copy what is left over
        result.append(left[i])
        i += 1
        steps.append(["write", start + len(result) - 1, result[-1]])
    while j < len(right):
        result.append(right[j])
        j += 1
        steps.append(["write", start + len(result) - 1, result[-1]])
    return result


def merge_sort(a, start, steps):
    # return a sorted copy of list a, recording every step in steps
    # Base case
    if len(a) <= 1:
        return a
    # divide
    mid = len(a) // 2
    left = a[:mid]
    right = a[mid:]
    # recursive calls
    left = merge_sort(left, start, steps)
    right = merge_sort(right, start + mid, steps)
    # merge
    return merge(left, right, start, steps)


def partition(a, low, high, steps):
    # use the last value as the pivot. Put smaller values on its left.
    pivot = a[high]
    i = low
    for j in range(low, high):
        steps.append(["compare", j, high])
        if a[j] < pivot:
            if i != j:
                a[i], a[j] = a[j], a[i]  # swap values
                steps.append(["swap", i, j])
            i += 1
    if i != high:
        a[i], a[high] = a[high], a[i]  # put the pivot in its place
        steps.append(["swap", i, high])
    return i


def quick_sort(a, low, high, steps):
    # sort a[low] to a[high] in place and record every step in steps
    if low < high:
        p = partition(a, low, high, steps)
        quick_sort(a, low, p - 1, steps)  # left part
        quick_sort(a, p + 1, high, steps)  # right part


# helper functions used by the GUI

def run_algorithm(name, data):
    # sort a copy of the data using the chosen algorithm and return the list of steps
    a = data.copy()
    steps = []
    if name == "Bubble Sort":
        bubble_sort(a, steps)
    elif name == "Selection Sort":
        selection_sort(a, steps)
    elif name == "Insertion Sort":
        insertion_sort(a, steps)
    elif name == "Merge Sort":
        merge_sort(a, 0, steps)
    elif name == "Quick Sort":
        quick_sort(a, 0, len(a) - 1, steps)
    return steps


def make_data(kind, n):
    # return a list of n integers in the specified order
    data = list(range(1, n + 1))
    if kind == "Random":
        random.shuffle(data)
    elif kind == "Nearly sorted":
        for k in range(max(1, n // 20)):  # about 5% of items out of place
            i = random.randrange(n)
            j = random.randrange(n)
            data[i], data[j] = data[j], data[i]
    elif kind == "Reversed":
        data.reverse()
    elif kind == "Few unique":
        levels = []
        for k in range(1, 6):
            levels.append(max(1, n * k // 5))
        data = []
        for k in range(n):
            data.append(random.choice(levels))
    return data