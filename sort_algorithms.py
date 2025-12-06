import math
import random
from statistics import mean
import timeit



def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    
    return merged


def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst

def mock_array(size: int) -> list[int]:
    return [random.randint(1, size * 5) for _ in range(size)]

def sorting_investigation():
    random.seed(42)
    REPS = 7  


    results = []

    for i in range(1, 13):
        n = 2 ** i

        ms_times = []
        ins_times = []
        ts_times = []

        for _ in range(REPS):
            base = mock_array(n)

            arr_for_merge  = base.copy()
            arr_for_insert = base.copy()
            arr_for_tim    = base.copy()

            ms_t  = timeit.timeit(lambda: merge_sort(arr_for_merge), number=1)
            ins_t = timeit.timeit(lambda: insertion_sort(arr_for_insert), number=1)
            ts_t  = timeit.timeit(lambda: arr_for_tim.sort(), number=1)

            ms_times.append(ms_t)
            ins_times.append(ins_t)
            ts_times.append(ts_t)

        results.append({'N': n, 'ms_times': mean(ms_times), 'ins_times': mean(ins_times), 'ts_times': mean(ts_times)} )
    return results
       
    
def show_results():
    results = sorting_investigation()

    print(f"{'Exacution time table':^60}")
    print("-" * 60)
    print(f"{'N':<10} | {'merge sort':<14} | {'insertion sort':<14} | {'timsort':<14} |")
    print("-" * 60)

    for r in results:
        print(f"{r['N']:<10} | {r['ms_times']:<14.6f} | {r['ins_times']:<14.6f} | {r['ts_times']:<14.6f}")

    print(f"{'Time complexity table':^60}")
    print("-" * 70)
    print(f"{'n growth':<16} | {'merge sort':^14} | {'insertion sort':^14} | {'timsort':^14} |")
    print(f"{' ':<16} | {'theor':<5} | {'empir':<6} | {'theor':<5} | {'empir':<6} | {'theor':<5} | {'empir':<6} |")
    print("-" * 70)

    
    for i, r in enumerate(results):
        if i > 0:
            prev_r = results[i-1]
            n1 = prev_r['N']
            n2 = r['N']
            n_growth = n2 / n1
        
            # Theoretical coefficients 
            ms_t = (n2 * math.log(n2)) / (n1 * math.log(n1))
            ins_t = (n2**2) / (n1**2)
            ts_t = (n2 * math.log(n2)) / (n1 * math.log(n1))

            # Empirical coefficients 
            ms_e = round(r['ms_times'] /prev_r['ms_times'], 3)
            ins_e = round(r['ins_times'] /prev_r['ins_times'], 3)
            ts_e = round(r['ts_times'] /prev_r['ts_times'], 3)

            growth_str = f"{n_growth}({prev_r['N']}->{r['N']})"
            print(f" {growth_str:<16}| {ms_t:<5.3f} | {ms_e:<6.3f} | {ins_t:<5.3f} | {ins_e:<6.3f} | {ts_t:<5.3f} | {ts_e:<6.3f} |")


    print("""Conclusions: 
          1)Insertion sort is faster than merge sort only for very small lists
          2)Merge sort scales better for larger inputs
          3)Timsort is the ultimate champion, combining merge sort and insertion sort into one adaptive, unbeatable algorithm.""")



show_results()