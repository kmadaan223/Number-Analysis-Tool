# Number Analysis Tool

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

def binary_search(arr, key):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def display_menu():
    print("\n=== Number Analysis Tool ===")
    print("1. Display numbers")
    print("2. Sort numbers")
    print("3. Search a number")
    print("4. Find maximum and minimum")
    print("5. Calculate sum and average")
    print("6. Exit")

# -------------------------
# Main Program
# -------------------------
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        print("Numbers:", numbers)

    elif choice == '2':
        print("Choose sorting algorithm:")
        print("1. Bubble Sort\n2. Selection Sort\n3. Merge Sort")
        sort_choice = input("Enter your choice: ")
        sorted_numbers = numbers.copy()
        if sort_choice == '1':
            bubble_sort(sorted_numbers)
            print("Sorted (Bubble Sort):", sorted_numbers)
        elif sort_choice == '2':
            selection_sort(sorted_numbers)
            print("Sorted (Selection Sort):", sorted_numbers)
        elif sort_choice == '3':
            merge_sort(sorted_numbers)
            print("Sorted (Merge Sort):", sorted_numbers)
        else:
            print("Invalid choice")

    elif choice == '3':
        key = int(input("Enter number to search: "))
        print("Choose search algorithm:")
        print("1. Linear Search\n2. Binary Search (requires sorted list)")
        search_choice = input("Enter your choice: ")
        if search_choice == '1':
            index = linear_search(numbers, key)
            if index != -1:
                print(f"Number found at index {index}")
            else:
                print("Number not found")
        elif search_choice == '2':
            sorted_numbers = numbers.copy()
            merge_sort(sorted_numbers)  # Ensure the list is sorted
            index = binary_search(sorted_numbers, key)
            if index != -1:
                print(f"Number found at index {index} (in sorted list)")
            else:
                print("Number not found")
        else:
            print("Invalid choice")

    elif choice == '4':
        print("Maximum:", max(numbers))
        print("Minimum:", min(numbers))

    elif choice == '5':
        print("Sum:", sum(numbers))
        print("Average:", sum(numbers)/len(numbers))

    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice, please try again.")
