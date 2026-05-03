#1 Algorithm Complexity Profiler Functionality
import time

# Hardcoded list for testing search
main_list = list(range(1000000)) 

student_id = "TUPM-25-4170"
target_value = int(student_id[-2:])

# Hardcoded list for duplicate testing
duplicate_list = [10, 25, 30, 45, 25, 60]

# --- Calculations ---

# A. Linear Search (O(n))
start = time.time()
for i in main_list:
    if i == target_value:
        break
linear_time = time.time() - start

# B. Binary Search (O(log n))
start = time.time()
low, high = 0, len(main_list) - 1
while low <= high:
    mid = (low + high) // 2
    if main_list[mid] == target_value:
        break
    elif main_list[mid] < target_value:
        low = mid + 1
    else:
        high = mid - 1
binary_time = time.time() - start

# C. Quadratic Duplicate Search (O(n^2))
start = time.time()
found_dup = False
for i in range(len(duplicate_list)):
    for j in range(i + 1, len(duplicate_list)):
        if duplicate_list[i] == duplicate_list[j]:
            found_dup = True
quad_time = time.time() - start

print("--- Algorithm Complexity Profiler ---")
print(f"Student ID: {student_id}")
print(f"Target Value: {target_value}")
print("-" * 45)
print("{:<20} {:<20}".format("Algorithm", "Time Taken (sec)"))
print("-" * 45)
print("{:<20} {:<20.8f}".format("Linear Search", linear_time))
print("{:<20} {:<20.8f}".format("Binary Search", binary_time))
print("{:<20} {:<20.8f}".format("Quadratic (Dup)", quad_time))


 #2 Recursive vs. Iterative Strategy Analysis 
import time

student_id = "TUPM-25-4170"
n_value = int(student_id[-1]) + 15

def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

start = time.time()
result = fib_iterative(n_value)
execution_time = time.time() - start

print("--- Fibonacci Strategy Analysis ---")
print(f"Student ID: {student_id}")
print("-" * 65)
print(f"{'Problem Size (n)':<20} {'Time Taken (sec)':<20} {'Result':<20}")
print("-" * 65)
print(f"{n_value:<20} {execution_time:<20.8f} {result:<20}")


#3 Sorting Algorithm Visual Comparator 
import time
import random

student_id = "TUPM-25-4170"
data_size = int(student_id[-3:]) + 50

original_list = random.sample(range(1000), data_size)


def bubble_sort(arr):
    n = len(arr)
    comparisons, swaps = 0, 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return comparisons, swaps

def selection_sort(arr):
    comparisons, swaps = 0, 0
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        swaps += 1
    return comparisons, swaps

def insertion_sort(arr):
    comparisons, swaps = 0, 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            comparisons += 1
            arr[j + 1] = arr[j]
            swaps += 1
            j -= 1
        arr[j + 1] = key
    return comparisons, swaps


results = []

for name, func in [("Bubble Sort", bubble_sort), 
                  ("Selection Sort", selection_sort), 
                  ("Insertion Sort", insertion_sort)]:
    
    test_list = original_list[:]
    
    start_time = time.time()
    comps, swps = func(test_list)
    end_time = time.time()
    
    total_time = end_time - start_time
    results.append([name, comps, swps, total_time])


print(f"Sorting Comparison (Data Size: {data_size})")
print("-" * 75)
print("{:<20} {:<15} {:<15} {:<15}".format("Algorithm", "Comparisons", "Swaps", "Time (sec)"))
print("-" * 75)

for r in results:
    print("{:<20} {:<15} {:<15} {:<15.6f}".format(r[0], r[1], r[2], r[3]))

best_algo = min(results, key=lambda x: x[3])[0]
print("-" * 75)
print(f"Recommendation: Based on the metrics, {best_algo} was the most efficient.")
